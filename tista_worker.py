"""
tista_worker.py - Always-On Headless Tista -> Shared FTP Auto-Downloader
Runs on Synology NAS (Python 3 stdlib only, zero GUI dependencies) or any always-on PC/server.

Reads shared config from:  <download_root>/_ordersync_tista_config.json
Writes live state to:      <download_root>/_ordersync_tista_state.json
Saves downloaded files to: <download_root>/<Order_ID>/<Vendor_Name>/...

Usage:
    python3 tista_worker.py --config /volume1/Dropbox-SSD/order/_ordersync_tista_config.json
    python3 tista_worker.py --root /volume1/Dropbox-SSD/order --once
    TISTA_SESSION_COOKIE="..." python3 tista_worker.py --root /volume1/Dropbox-SSD/order
"""

import argparse
import html as html_lib
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path

CONFIG_FILENAME = "_ordersync_tista_config.json"
STATE_FILENAME = "_ordersync_tista_state.json"
TISTA_BASE_URL = "https://tista.app"
DEFAULT_STATUSES = ["scheduled_fulfillment", "fulfilled"]
USER_AGENT = "Path-OrderSync-Pro-TistaWorker/1.0"


def sanitize_path_segment(name: str, fallback: str = "Unknown") -> str:
    """Removes Windows/SMB/NAS invalid filename characters."""
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "_", str(name or "")).strip(" .")
    return cleaned or fallback


def atomic_write_json(path: Path, data: dict) -> None:
    """Writes JSON atomically using a temporary file + os.replace to avoid corruption on SMB/NAS."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
        os.replace(tmp_path, str(path))
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def load_json_safe(path: Path, default: dict) -> dict:
    try:
        if path.is_file():
            with open(path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            if isinstance(data, dict):
                return data
    except Exception:
        pass
    return dict(default)


def build_default_config(download_root: str) -> dict:
    today = datetime.now().strftime("%d/%m/%y")
    return {
        "enabled": False,
        "download_root": download_root,
        "target_date_from": today,
        "target_date_to": today,
        "statuses": list(DEFAULT_STATUSES),
        "poll_interval_seconds": 60,
        "tista_base_url": TISTA_BASE_URL,
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def parse_tista_orders_json(payload: dict) -> list:
    """
    Normalizes Tista /orders.json response into a list of dicts:
    [{"order_id": str, "assignment_id": str, "status": str, "vendor": str}]
    Handles both list payloads and dict payloads containing 'orders' / 'data' / 'items'.
    """
    rows = []
    if isinstance(payload, list):
        items = payload
    elif isinstance(payload, dict):
        items = payload.get("orders") or payload.get("data") or payload.get("items") or []
    else:
        return rows

    for item in items:
        if not isinstance(item, dict):
            continue
        order_id = str(
            item.get("orderName")
            or item.get("order_number")
            or item.get("order_id")
            or item.get("id")
            or ""
        ).strip().lstrip("#")
        status = str(item.get("status") or item.get("assignment_status") or "").strip().lower()
        assignments = item.get("orderAssignments") or item.get("order_assignments") or item.get("assignments")
        if isinstance(assignments, list) and assignments:
            for a in assignments:
                if not isinstance(a, dict):
                    continue
                aid = str(a.get("id") or a.get("assignmentId") or a.get("assignment_id") or "").strip()
                a_status = str(a.get("status") or status).strip().lower()
                vendor = str(
                    a.get("locationName")
                    or a.get("location_name")
                    or a.get("vendor")
                    or (a.get("location") or {}).get("name")
                    if isinstance(a.get("location"), dict)
                    else a.get("locationName") or a.get("location_name") or a.get("vendor") or ""
                ).strip()
                if order_id and aid:
                    rows.append({
                        "order_id": order_id,
                        "assignment_id": aid,
                        "status": a_status,
                        "vendor": vendor,
                    })
        else:
            aid = str(item.get("assignment_id") or item.get("id") or "").strip()
            vendor = str(item.get("location_name") or item.get("vendor") or "").strip()
            if order_id and aid:
                rows.append({
                    "order_id": order_id,
                    "assignment_id": aid,
                    "status": status,
                    "vendor": vendor,
                })
    return rows


class _CompletedLinksHTMLParser(HTMLParser):
    """
    Extracts vendor names and Dropbox delivery links from Tista's assignment_details HTML.
    Target structure:
      <p><strong>Completed links - </strong></p>
      <div class="border border-1 rounded p-2 mb-2 bg-white">
        <h4>Added by <span class="badge rounded">...Vendor Name</span></h4>
        <div class="mt-2"><strong>Completed</strong></div>
        <div><a href="https://www.dropbox.com/...">...</a></div>
      </div>
    """

    def __init__(self):
        super().__init__()
        self.results = {}  # vendor_name -> [url, ...]
        self._in_card = False
        self._card_depth = 0
        self._in_h4 = False
        self._h4_text = []
        self._current_vendor = None
        self._seen_completed_marker = False
        self._text_buf = []

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        cls = attrs_dict.get("class", "") or ""
        if tag == "div" and "border" in cls and "rounded" in cls and "bg-white" in cls:
            self._in_card = True
            self._card_depth = 1
            self._current_vendor = None
            return
        if self._in_card and tag == "div":
            self._card_depth += 1
        if self._in_card and tag == "h4":
            self._in_h4 = True
            self._h4_text = []
        if self._in_card and tag == "a":
            href = (attrs_dict.get("href") or "").strip()
            if href and "dropbox.com" in href.lower() and "/search/" not in href.lower():
                vendor = self._current_vendor or "General"
                self.results.setdefault(vendor, [])
                if href not in self.results[vendor]:
                    self.results[vendor].append(href)

    def handle_endtag(self, tag):
        if self._in_h4 and tag == "h4":
            self._in_h4 = False
            raw_vendor = html_lib.unescape("".join(self._h4_text)).strip()
            raw_vendor = re.sub(r"^\s*added\s+by\s*", "", raw_vendor, flags=re.IGNORECASE).strip()
            raw_vendor = re.sub(r"\s+", " ", raw_vendor)
            if raw_vendor:
                self._current_vendor = raw_vendor
                self.results.setdefault(raw_vendor, [])
        if self._in_card and tag == "div":
            self._card_depth -= 1
            if self._card_depth <= 0:
                self._in_card = False
                self._current_vendor = None

    def handle_data(self, data):
        if self._in_h4:
            self._h4_text.append(data)
        if "completed links" in data.lower():
            self._seen_completed_marker = True


def extract_assignment_header_url(html_text: str, base_url: str, assignment_id: str) -> str:
    """Extracts the <turbo-frame id='order_assignment_<id>_header' src='...'> URL."""
    pattern = rf'<turbo-frame[^>]*id=["\']order_assignment_{re.escape(str(assignment_id))}_header["\'][^>]*src=["\']([^"\']+)["\']'
    m = re.search(pattern, html_text or "", flags=re.IGNORECASE)
    if not m:
        pattern_rev = rf'<turbo-frame[^>]*src=["\']([^"\']+)["\'][^>]*id=["\']order_assignment_{re.escape(str(assignment_id))}_header["\']'
        m = re.search(pattern_rev, html_text or "", flags=re.IGNORECASE)
    if not m:
        # Generic fallback: any assignment_header/<id> path
        m = re.search(rf'src=["\']([^"\']*assignment_header/{re.escape(str(assignment_id))}[^"\']*)["\']', html_text or "", flags=re.IGNORECASE)
    if not m:
        return ""
    src = html_lib.unescape(m.group(1)).strip()
    return urllib.parse.urljoin(base_url.rstrip("/") + "/", src)


def parse_completed_links_html(html_text: str, default_vendor: str = "General") -> dict:
    """
    Parses Tista assignment_details HTML and returns:
    { "Vendor Name": ["https://www.dropbox.com/t/...", ...] }
    Falls back to scanning all non-search dropbox.com links if vendor cards differ slightly.
    """
    text = html_text or ""
    parser = _CompletedLinksHTMLParser()
    parser.feed(text)
    results = {v: links for v, links in parser.results.items() if links}
    if results:
        return results

    # Fallback: collect any non-search Dropbox links in the HTML
    fallback_links = []
    for m in re.finditer(r'href=["\'](https?://[^"\']*dropbox\.com/[^"\']+)["\']', text, flags=re.IGNORECASE):
        url = html_lib.unescape(m.group(1)).strip()
        if "/search/" in url.lower() or url in fallback_links:
            continue
        fallback_links.append(url)
    if fallback_links:
        v_name = sanitize_path_segment(default_vendor, "General")
        return {v_name: fallback_links}
    return {}


def to_dropbox_download_url(url: str) -> str:
    """Converts standard Dropbox share links to direct download (?dl=1)."""
    parsed = urllib.parse.urlparse(url)
    if "dropbox.com" not in parsed.netloc.lower():
        return url
    # Transfer links (/t/...) do not always accept ?dl=1 directly; leave as-is for transfer handler.
    if parsed.path.startswith("/t/"):
        return url
    qs = urllib.parse.parse_qs(parsed.query)
    qs["dl"] = ["1"]
    new_query = urllib.parse.urlencode(qs, doseq=True)
    return urllib.parse.urlunparse(parsed._replace(query=new_query))


def fetch_url(url: str, cookie: str = "", timeout: int = 30, extra_headers: dict = None) -> bytes:
    headers = {"User-Agent": USER_AGENT}
    if cookie:
        headers["Cookie"] = cookie
    if extra_headers:
        headers.update(extra_headers)
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} {exc.reason} on {url}") from exc


def _extract_or_move_download(tmp_file: str, target_dir: Path, suggested_name: str = "download.bin") -> int:
    """Extracts ZIP archives safely into target_dir, or moves a single downloaded file there."""
    if zipfile.is_zipfile(tmp_file):
        saved = 0
        with zipfile.ZipFile(tmp_file, "r") as zf:
            for member in zf.infolist():
                if member.is_dir():
                    continue
                safe_rel = os.path.normpath(member.filename).lstrip("/\\")
                if safe_rel.startswith(".."):
                    continue
                dest = target_dir / safe_rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member) as src, open(dest, "wb") as dst:
                    dst.write(src.read())
                saved += 1
        os.unlink(tmp_file)
        return saved

    fname = sanitize_path_segment(suggested_name, "download.bin")
    dest = target_dir / fname
    os.replace(tmp_file, str(dest))
    return 1


def download_dropbox_transfer_with_playwright(url: str, target_dir: Path, timeout_ms: int = 300000) -> int:
    """Downloads a Dropbox Transfer (/t/...) link using headless Playwright Chromium."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise RuntimeError(
            "Playwright not installed. Run: pip install playwright && playwright install chromium"
        ) from exc

    target_dir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            context = browser.new_context(
                accept_downloads=True,
                user_agent=(
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
                ),
            )
            page = context.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(4000)

            # Dismiss cookie banner if present
            for sel in (
                'button:has-text("Accept all")',
                'button:has-text("Decline")',
                'button:has-text("Got it")',
            ):
                try:
                    b = page.locator(sel).first
                    if b.is_visible(timeout=800):
                        b.click()
                        page.wait_for_timeout(500)
                        break
                except Exception:
                    pass

            dl_btn = None
            candidates = [
                page.get_by_role("button", name=re.compile(r"download", re.IGNORECASE)).first,
                page.get_by_role("link", name=re.compile(r"download", re.IGNORECASE)).first,
                page.locator('button:has-text("Download"), a:has-text("Download"), [data-testid*="download"]').first,
            ]
            for loc in candidates:
                try:
                    loc.wait_for(state="visible", timeout=10000)
                    dl_btn = loc
                    break
                except Exception:
                    continue

            if dl_btn is None:
                title = page.title()
                btns = [t.strip() for t in page.locator("button, a").all_inner_texts() if t.strip()][:15]
                raise RuntimeError(f"Download button not found on Dropbox Transfer (title={title!r}, visible={btns})")

            with page.expect_download(timeout=timeout_ms) as dl_info:
                dl_btn.click()
            download = dl_info.value
            fd, tmp_file = tempfile.mkstemp(prefix=".dl_pw_", dir=str(target_dir))
            os.close(fd)
            download.save_as(tmp_file)
            suggested = download.suggested_filename or "transfer_download.zip"
            return _extract_or_move_download(tmp_file, target_dir, suggested_name=suggested)
        finally:
            browser.close()


def download_link_to_dir(url: str, target_dir: Path, timeout: int = 120) -> int:
    """
    Downloads a Dropbox link into target_dir.
    - Standard share links: direct HTTP ?dl=1 streaming (ZIP extract or single file).
    - Dropbox Transfer (/t/...) links: automatic fallback to headless Playwright Chromium.
    Returns number of files saved.
    """
    target_dir.mkdir(parents=True, exist_ok=True)
    dl_url = to_dropbox_download_url(url)
    req = urllib.request.Request(dl_url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        content_type = (resp.headers.get("Content-Type") or "").lower()
        disposition = resp.headers.get("Content-Disposition") or ""
        if "text/html" in content_type and "/t/" in url:
            print(f"[tista_worker] Using Playwright for Dropbox Transfer: {url}")
            return download_dropbox_transfer_with_playwright(url, target_dir)

        fd, tmp_file = tempfile.mkstemp(prefix=".dl_", dir=str(target_dir))
        try:
            with os.fdopen(fd, "wb") as out_f:
                while True:
                    chunk = resp.read(1024 * 256)
                    if not chunk:
                        break
                    out_f.write(chunk)

            m = re.search(r'filename="?([^";]+)"?', disposition)
            suggested = m.group(1) if m else Path(urllib.parse.urlparse(url).path).name
            return _extract_or_move_download(tmp_file, target_dir, suggested_name=suggested)
        except Exception:
            try:
                os.unlink(tmp_file)
            except OSError:
                pass
            raise


def run_once(download_root: str, session_cookie: str = "", config_override: dict = None) -> dict:
    root = Path(download_root)
    config_path = root / CONFIG_FILENAME
    state_path = root / STATE_FILENAME

    cfg = config_override if config_override is not None else load_json_safe(config_path, build_default_config(download_root))
    state = load_json_safe(state_path, {"orders": {}, "last_run": None, "worker_status": "idle"})

    if not cfg.get("enabled", False):
        state["worker_status"] = "paused"
        state["last_run"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        atomic_write_json(state_path, state)
        return state

    state["worker_status"] = "running"
    state["last_run"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    orders_state = state.setdefault("orders", {})

    base_url = str(cfg.get("tista_base_url") or TISTA_BASE_URL).rstrip("/")
    date_from = cfg.get("target_date_from") or datetime.now().strftime("%d/%m/%y")
    date_to = cfg.get("target_date_to") or date_from
    statuses = [str(s).strip().lower() for s in (cfg.get("statuses") or DEFAULT_STATUSES)]

    for st_slug in statuses:
        page = 1
        while True:
            query = urllib.parse.urlencode({
                "q[order_assignments_status_eq]": st_slug,
                "q[created_at_between]": f"{date_from} - {date_to}",
                "page": page,
                "per": 25,
            })
            api_url = f"{base_url}/orders.json?{query}"
            print(f"[tista_worker] Fetching: {api_url}")
            raw = fetch_url(api_url, cookie=session_cookie)
            payload = json.loads(raw.decode("utf-8"))
            order_rows = parse_tista_orders_json(payload)
            print(f"[tista_worker] Found {len(order_rows)} row(s) for {st_slug} page={page}")
            if not order_rows:
                break
            if isinstance(payload, dict):
                sample_items = payload.get("orders") or payload.get("data") or payload.get("items") or []
                if sample_items and isinstance(sample_items[0], dict):
                    print(f"[tista_worker] Sample order keys: {list(sample_items[0].keys())}")

            for row in order_rows:
                oid = sanitize_path_segment(row["order_id"])
                aid = row["assignment_id"]
                detail_url = f"{base_url}/team_coordinator/assignment_details/{urllib.parse.quote(aid)}"
                print(f"[tista_worker] Checking order #{oid}: {detail_url}")
                try:
                    html_bytes = fetch_url(detail_url, cookie=session_cookie)
                except Exception as exc:
                    print(f"[tista_worker] Skipping order #{oid}: {exc}")
                    continue
                html_text = html_bytes.decode("utf-8", errors="replace")
                vendor_links = parse_completed_links_html(html_text, default_vendor=row.get("vendor") or "General")
                if not vendor_links:
                    header_url = extract_assignment_header_url(html_text, base_url, aid)
                    if header_url:
                        print(f"[tista_worker] Order #{oid} fetching header frame: {header_url}")
                        try:
                            hdr_bytes = fetch_url(
                                header_url,
                                cookie=session_cookie,
                                extra_headers={"Turbo-Frame": f"order_assignment_{aid}_header"},
                            )
                            hdr_text = hdr_bytes.decode("utf-8", errors="replace")
                            vendor_links = parse_completed_links_html(hdr_text, default_vendor=row.get("vendor") or "General")
                        except Exception as exc:
                            print(f"[tista_worker] Order #{oid} header frame error: {exc}")
                print(f"[tista_worker] Order #{oid} vendor links found: {vendor_links}")

                o_entry = orders_state.setdefault(oid, {
                    "order_id": oid,
                    "status": row["status"],
                    "vendors": {},
                    "updated_at": None,
                })
                o_entry["status"] = row["status"]
                for vendor_name, links in vendor_links.items():
                    safe_vendor = sanitize_path_segment(vendor_name)
                    v_entry = o_entry["vendors"].setdefault(safe_vendor, {
                        "vendor": safe_vendor,
                        "status": "pending",
                        "downloaded_links": [],
                        "files_saved": 0,
                        "last_error": "",
                    })
                    vendor_dir = root / oid / safe_vendor
                    for link in links:
                        if link in v_entry["downloaded_links"]:
                            continue
                        v_entry["status"] = "downloading"
                        atomic_write_json(state_path, state)
                        try:
                            saved = download_link_to_dir(link, vendor_dir)
                            v_entry["downloaded_links"].append(link)
                            v_entry["files_saved"] = int(v_entry.get("files_saved", 0)) + saved
                            v_entry["status"] = "completed"
                            v_entry["last_error"] = ""
                        except Exception as exc:
                            v_entry["status"] = "failed"
                            v_entry["last_error"] = str(exc)
                o_entry["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                atomic_write_json(state_path, state)

            if len(order_rows) < 25:
                break
            page += 1

    state["worker_status"] = "idle"
    state["last_run"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    atomic_write_json(state_path, state)
    return state


def main():
    ap = argparse.ArgumentParser(description="Path OrderSync Pro - Always-On Tista FTP Auto-Downloader")
    ap.add_argument("--root", required=True, help="Shared FTP/NAS download root folder")
    ap.add_argument("--once", action="store_true", help="Run one sync cycle and exit")
    args = ap.parse_args()

    cookie = os.environ.get("TISTA_SESSION_COOKIE", "")
    if args.once:
        run_once(args.root, session_cookie=cookie)
        return

    print(f"[tista_worker] Starting daemon watching: {args.root}")
    while True:
        try:
            cfg = load_json_safe(Path(args.root) / CONFIG_FILENAME, build_default_config(args.root))
            run_once(args.root, session_cookie=cookie, config_override=cfg)
            interval = max(15, int(cfg.get("poll_interval_seconds", 60)))
        except Exception as exc:
            print(f"[tista_worker] Error: {exc}", file=sys.stderr)
            interval = 60
        time.sleep(interval)


if __name__ == "__main__":
    main()
