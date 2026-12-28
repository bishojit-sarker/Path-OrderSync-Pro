import customtkinter as ctk

# Enable seamless compatibility for CTk widgets with legacy tkinter .config() and parameters

def _patch_ctk_compatibility():

    def _patch_one_class(cls):

        orig_conf = cls.configure

        def _compat_conf(self, *args, **kwargs):

            if "bg" in kwargs:

                kwargs["fg_color"] = kwargs.pop("bg")

            if "fg" in kwargs:

                kwargs["text_color"] = kwargs.pop("fg")

            if "activebackground" in kwargs:

                kwargs["hover_color"] = kwargs.pop("activebackground")

            if "activeforeground" in kwargs:

                kwargs.pop("activeforeground")

            if "bd" in kwargs:

                kwargs["border_width"] = kwargs.pop("bd")

            if "borderwidth" in kwargs:

                kwargs["border_width"] = kwargs.pop("borderwidth")

            if "highlightthickness" in kwargs:

                kwargs.pop("highlightthickness")

            if "highlightbackground" in kwargs:

                kwargs.pop("highlightbackground")

            if "relief" in kwargs:

                kwargs.pop("relief")

            if "padx" in kwargs and not isinstance(self, (ctk.CTk, ctk.CTkToplevel)):

                kwargs.pop("padx")

            if "pady" in kwargs and not isinstance(self, (ctk.CTk, ctk.CTkToplevel)):

                kwargs.pop("pady")

            return orig_conf(self, *args, **kwargs)

        cls.configure = _compat_conf

        cls.config = _compat_conf

    for cls in [ctk.CTk, ctk.CTkToplevel, ctk.CTkFrame, ctk.CTkButton, ctk.CTkLabel, ctk.CTkEntry, ctk.CTkTextbox, ctk.CTkProgressBar, ctk.CTkCheckBox, ctk.CTkScrollableFrame]:

        _patch_one_class(cls)

_patch_ctk_compatibility()

import os

import sys

import json

import re

import time

import shutil

import subprocess

import threading

import ctypes

import urllib.request

import webbrowser

from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import deque
import queue
import tkinter as tk
import tkinter.font as tkFont
from tkinter import ttk, messagebox, filedialog

from datetime import datetime

from PIL import Image, ImageDraw, ImageFont, ImageTk

def get_app_dir():

    if getattr(sys, "frozen", False):

        return os.path.dirname(sys.executable)

    return os.path.dirname(os.path.abspath(__file__))

def get_icon_dir():
    """Resolves the Icon directory reliably across frozen (_MEIPASS) and dev environments."""
    candidates = []
    if hasattr(sys, "_MEIPASS"):
        candidates.append(os.path.join(sys._MEIPASS, "Icon"))
        candidates.append(os.path.join(sys._MEIPASS, "assets", "Icon"))
    candidates.append(os.path.join(APP_DIR, "Icon"))
    candidates.append(os.path.join(APP_DIR, "assets", "Icon"))
    try:
        candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "Icon"))
    except Exception:
        pass
    for cand in candidates:
        if os.path.isdir(cand) and os.path.isfile(os.path.join(cand, "Settings.png")):
            return cand
    for cand in candidates:
        if os.path.isdir(cand):
            return cand
    return os.path.join(APP_DIR, "Icon")

def get_assets_dir():

    # Check bundled _MEIPASS first when frozen

    if hasattr(sys, "_MEIPASS"):

        bundled = os.path.join(sys._MEIPASS, "assets")

        if os.path.isdir(bundled):

            return bundled

    app_dir = os.path.dirname(sys.executable) if getattr(sys, "frozen", False) else os.path.dirname(os.path.abspath(__file__))

    return os.path.join(app_dir, "assets")

APP_DIR = get_app_dir()

CONFIG_FILE = os.path.join(APP_DIR, "config.json")

HISTORY_FILE = os.path.join(APP_DIR, "history.json")

APP_NAME = "Path OrderSync Pro"

APP_TAGLINE = "Sync Smarter. Work Faster. Better Quality."

CURRENT_VERSION = "v2.1.0"

UPDATE_CHANNEL = "dev"  # "stable" (main) or "dev" (Development pre-releases)

GITHUB_REPO = "bishojit-sarker/Path-OrderSync-Pro"

ASSETS_DIR = get_assets_dir()

LOGO_HEADER_PATH = os.path.join(ASSETS_DIR, "logo_header.png")

LOGO_LARGE_PATH = os.path.join(ASSETS_DIR, "logo_64.png")

APP_ICON_PATH = os.path.join(ASSETS_DIR, "app_icon.ico")

# ----------------------------------------------------------------------
# Exact Picture Style Design Tokens (Unified Brand Colors & Accessible Pairs)
# ----------------------------------------------------------------------

BRAND_THEMES = {
    "light": {
        "id": "light",
        "name": "Light Theme (Ice Slate & Royal Navy)",
        "bg_canvas": "#ebf4fb",       # Soft pastel ice-blue canvas
        "bg_card": "#ffffff",         # Pure crisp white cards
        "bg_input": "#ffffff",        # Pure white inputs
        "border": "#d1e1ee",          # Soft clean border
        "text_main": "#0f172a",       # Slate-900 (High contrast, 17.8:1)
        "text_muted": "#475569",      # Slate-600 (Accessible secondary, 7.5:1)
        "primary": "#292194",         # Brand Primary: Deep Royal Navy (12.0:1 on white text)
        "primary_hover": "#1e1870",   # Darkened Navy hover
        "secondary": "#7bb5ef",       # Brand Secondary: Sky Blue (Cloud Sync)
        "secondary_hover": "#5a9fe6", # Darker Sky Blue
        "secondary_text": "#0b1b36",  # High contrast navy text for Sky Blue (7.9:1)
        "accent": "#f6ce4c",          # Brand Accent: Sunburst Amber (Warm Gold)
        "accent_hover": "#e5bc36",    # Muted Gold hover
        "supporting": "#9b93ee",      # Brand Supporting: Lavender / Periwinkle
        "supporting_hover": "#857be8",
        "danger": "#e66360",          # Brand Danger: Coral Red
        "danger_hover": "#d14d4a",
        "danger_inline": "#b91c1c",   # Accessible red for normal text (6.4:1)
        "success": "#047857",         # Emerald-700 (High contrast green on white, 5.48:1)
        "success_hover": "#065f46",
        "btn_close_bg": "#e2e8f0",    # Accessible secondary button background
        "btn_close_fg": "#0f172a",    # Accessible secondary button text (14.5:1)
        "btn_secondary_bg": "#ffffff", # Elevated secondary button
        "btn_secondary_hover": "#f1f5f9",
        "btn_secondary_fg": "#0f172a",
        "btn_disabled_bg": "#e2e8f0",
        "btn_disabled_fg": "#94a3b8",
        "tree_bg": "#ffffff",
        "tree_heading": "#f1f6fb",
        "tree_select": "#F5F4FD",
        "tree_select_fg": "#1F1D2F",
        "status_local_bg": "#FFFFFF",
        "status_local_fg": "#1F1D2F",
        "status_sync_bg": "#FFFFFF",
        "status_sync_fg": "#1F1D2F",
        "status_cloud_bg": "#FFFFFF",
        "status_cloud_fg": "#1F1D2F",
        "status_notfound_bg": "#FFFFFF",
        "status_notfound_fg": "#1F1D2F",
        "status_ftp_bg": "#FFFFFF",
        "status_ftp_fg": "#1F1D2F",
        "row_sync_bg": "#e1effe",
        "row_sync_fg": "#1e429f",
        "action_btn_make_local_bg": "#292194",
        "action_btn_make_local_fg": "#ffffff",
        "action_btn_free_space_bg": "#7bb5ef",
        "action_btn_free_space_fg": "#0b1b36",
        "action_btn_pause_bg": "#f6ce4c",
        "action_btn_pause_fg": "#181825",
        "action_btn_stop_bg": "#e66360",
        "action_btn_stop_fg": "#ffffff",
        "drive_gauge_bg": "#292194"
    },
    "dark": {
        "id": "dark",
        "name": "Dark Theme (Midnight Slate & Royal Glow)",
        "bg_canvas": "#0c1024",       # Deep Midnight Navy canvas
        "bg_card": "#161c36",         # Dark elevated slate containers
        "bg_input": "#10162b",        # Recessed dark input fields
        "border": "#263056",          # Subtle navy border
        "text_main": "#f8fafc",       # Crisp white text (16.0:1)
        "text_muted": "#94a3b8",      # Muted secondary text (6.5:1)
        "primary": "#34d399",         # Vibrant Mint Green CTA for dark contrast
        "primary_hover": "#10b981",
        "secondary": "#7bb5ef",       # Brand Secondary: Vivid Sky Blue
        "secondary_hover": "#5a9fe6",
        "secondary_text": "#08182d",  # High contrast text for Cyan/Sky Blue
        "accent": "#f6ce4c",          # Brand Accent: Amber Gold
        "accent_hover": "#e5bc36",
        "supporting": "#9b93ee",      # Brand Supporting: Lavender / Periwinkle
        "supporting_hover": "#857be8",
        "danger": "#e66360",          # Brand Danger: Coral Red
        "danger_hover": "#d14d4a",
        "danger_inline": "#fca5a5",   # High-contrast light coral text for dark mode
        "success": "#34d399",         # Vibrant Mint Green (8.7:1)
        "success_hover": "#10b981",
        "btn_close_bg": "#263056",    # Accessible dark secondary button background
        "btn_close_fg": "#f8fafc",    # Accessible dark secondary button text
        "btn_secondary_bg": "#1e293b", # Elevated dark secondary button
        "btn_secondary_hover": "#334155",
        "btn_secondary_fg": "#f8fafc",
        "btn_disabled_bg": "#1e293b",
        "btn_disabled_fg": "#64748b",
        "tree_bg": "#10162b",
        "tree_heading": "#161c36",
        "tree_select": "#222d52",
        "tree_select_fg": "#7bb5ef",
        "status_local_bg": "#064e3b",
        "status_local_fg": "#34d399",
        "status_sync_bg": "#0891b2",
        "status_sync_fg": "#ffffff",
        "status_cloud_bg": "#1e293b",
        "status_cloud_fg": "#94a3b8",
        "status_notfound_bg": "#7f1d1d",
        "status_notfound_fg": "#fca5a5",
        "status_ftp_bg": "#2e1065",
        "status_ftp_fg": "#c084fc",
        "row_sync_bg": "#0c4a6e",
        "row_sync_fg": "#38bdf8",
        "action_btn_make_local_bg": "#34d399",
        "action_btn_make_local_fg": "#06281e",
        "action_btn_free_space_bg": "#7bb5ef",
        "action_btn_free_space_fg": "#08182d",
        "action_btn_pause_bg": "#f6ce4c",
        "action_btn_pause_fg": "#1e1805",
        "action_btn_stop_bg": "#e66360",
        "action_btn_stop_fg": "#ffffff",
        "drive_gauge_bg": "#7bb5ef"
    }
}

# Windows Cloud Filter Attributes

FILE_ATTRIBUTE_PINNED = 0x80000

FILE_ATTRIBUTE_UNPINNED = 0x100000

FILE_ATTRIBUTE_REPARSE_POINT = 0x400

FILE_ATTRIBUTE_RECALL_ON_DATA_ACCESS = 0x400000

FILE_ATTRIBUTE_OFFLINE = 0x1000

def format_bytes(num_bytes):

    """Formats raw bytes into human-readable B, KB, MB, GB, TB."""

    if not num_bytes or num_bytes <= 0:

        return "0 B"

    units = ["B", "KB", "MB", "GB", "TB"]

    unit_idx = 0

    size = float(num_bytes)

    while size >= 1024.0 and unit_idx < len(units) - 1:

        size /= 1024.0

        unit_idx += 1

    if unit_idx == 0:

        return f"{int(size)} B"

    return f"{size:.2f} {units[unit_idx]}"

def parse_bytes_str(s):
    """Parses a formatted size string like '634.04 MB' or '1.22 GB' back into byte integer."""
    if not s or not isinstance(s, str):
        return 0
    s = s.strip()
    match = re.match(r"^([\d.]+)\s*([KMGTP]?B?)$", s, re.IGNORECASE)
    if not match:
        return 0
    val, unit = match.groups()
    try:
        val = float(val)
    except ValueError:
        return 0
    unit = unit.upper()
    factors = {"B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3, "TB": 1024**4, "PB": 1024**5}
    if unit not in factors and unit:
        unit = unit + "B" if not unit.endswith("B") else unit
    return int(val * factors.get(unit, 1))

def format_eta(seconds):
    """Formats estimated seconds remaining into a human-readable string (e.g. 45s, 1m 24s, 2h 15m)."""
    if seconds is None or seconds <= 0:
        return "0s"
    s = int(seconds)
    if s < 60:
        return f"{s}s"
    m = s // 60
    rem_s = s % 60
    if m < 60:
        return f"{m}m {rem_s}s" if rem_s > 0 else f"{m}m"
    h = m // 60
    rem_m = m % 60
    return f"{h}h {rem_m}m"

def format_speed(bps):
    """Formats bytes per second into human-readable speed (e.g. 850 KB/s, 12.4 MB/s)."""
    if bps is None or bps <= 0:
        return "0 KB/s"
    if bps >= 1024 * 1024 * 1024:
        return f"{bps / (1024 * 1024 * 1024):.2f} GB/s"
    elif bps >= 1024 * 1024:
        return f"{bps / (1024 * 1024):.1f} MB/s"
    elif bps >= 1024:
        return f"{bps / 1024:.1f} KB/s"
    else:
        return f"{bps:.0f} B/s"

def get_drive_space_info(path):

    """Returns disk usage metrics for the drive containing path."""

    try:

        target = path if (path and os.path.exists(path)) else os.environ.get("SystemDrive", "C:")

        usage = shutil.disk_usage(target)

        drive = os.path.splitdrive(os.path.abspath(target))[0].upper()

        if not drive:

            drive = "C:"

        free_pct = (usage.free / usage.total) * 100 if usage.total > 0 else 0

        return {

            "drive": drive,

            "free": usage.free,

            "total": usage.total,

            "used": usage.used,

            "free_pct": free_pct,

            "free_str": format_bytes(usage.free),

            "total_str": format_bytes(usage.total),

            "used_str": format_bytes(usage.used)

        }

    except Exception:

        return {

            "drive": "C:",

            "free": 0, "total": 0, "used": 0, "free_pct": 0,

            "free_str": "N/A", "total_str": "N/A", "used_str": "N/A"

        }

def get_folder_size_bytes(folder_path):

    """Calculates total physical file size inside folder_path."""

    total = 0

    if not folder_path or not os.path.isdir(folder_path):

        return 0

    try:

        for root, _, files in os.walk(folder_path):

            for f in files:

                fp = os.path.join(root, f)

                try:

                    total += os.path.getsize(fp)

                except Exception:

                    pass

    except Exception:

        pass

    return total

def load_history():

    if os.path.exists(HISTORY_FILE):

        try:

            with open(HISTORY_FILE, "r", encoding="utf-8") as f:

                return json.load(f)

        except Exception:

            pass

    return {}

def save_history(hist):

    try:

        with open(HISTORY_FILE, "w", encoding="utf-8") as f:

            json.dump(hist, f, indent=2)

    except Exception:

        pass

def mark_order_history(order_id, vendor, folder_path, status, file_count=0, size_bytes=None):

    hist = load_history()

    key = f"{order_id}_{vendor}" if vendor and vendor != "-" else str(order_id)

    entry = hist.get(key, {})

    now_str = datetime.now().strftime("%Y-%m-%d %I:%M %p")

    if status == "local":

        if size_bytes is None or size_bytes <= 0:

            size_bytes = get_folder_size_bytes(folder_path) if folder_path else 0

    else:

        size_bytes = 0

    entry.update({

        "order_id": str(order_id),

        "vendor": vendor,

        "path": folder_path,

        "status": status,  # "local" or "online"

        "files": file_count,

        "size_bytes": size_bytes,

        "last_updated": now_str

    })

    if status == "local" and "downloaded_at" not in entry:

        entry["downloaded_at"] = now_str

    elif status == "online":

        entry["freed_at"] = now_str

    hist[key] = entry

    save_history(hist)

def get_tracked_local_orders():

    hist = load_history()

    local_orders = []

    for key, item in hist.items():

        if item.get("status") == "local":

            p = item.get("path")

            if p and os.path.isdir(p):

                local_orders.append(item)

    return local_orders

def get_tracked_local_storage_stats():

    """

    Calculates total orders and bytes currently tracked as local on disk.

    Returns (order_count, total_bytes, formatted_size_str).

    """

    tracked = get_tracked_local_orders()

    total_bytes = 0

    for it in tracked:

        sz = it.get("size_bytes")

        if sz is not None and isinstance(sz, (int, float)) and sz > 0:

            total_bytes += sz

        else:

            p = it.get("path")

            if p and os.path.isdir(p):

                calc_sz = get_folder_size_bytes(p)

                it["size_bytes"] = calc_sz

                total_bytes += calc_sz

    return len(tracked), total_bytes, format_bytes(total_bytes)

def is_folder_local_on_disk(folder_path):

    if not os.path.isdir(folder_path):

        return False, 0

    kernel32 = ctypes.windll.kernel32 if hasattr(ctypes, "windll") else None

    if not kernel32:

        return False, 0

    has_local = False

    file_count = 0

    for root, _, files in os.walk(folder_path):

        for f in files:

            file_count += 1

            fp = os.path.join(root, f)

            try:

                attrs = kernel32.GetFileAttributesW(fp)

                if attrs != -1 and (attrs & FILE_ATTRIBUTE_PINNED):

                    has_local = True

                    break

            except Exception:

                pass

        if has_local:

            break

    return has_local, file_count

def parse_version_tuple(tag):

    """Extracts integer version components e.g. 'v1.4.0' -> (1, 4, 0)."""

    nums = re.findall(r"\d+", str(tag))

    return tuple(int(n) for n in nums) if nums else (0, 0, 0)

def cleanup_old_executable():

    try:

        old_exe = sys.executable + ".old"

        if os.path.exists(old_exe):

            os.remove(old_exe)

    except Exception:

        pass

def get_local_version_notes(version):

    """Extracts changelog release notes for the specified version from CHANGELOG.md."""

    changelog_path = os.path.join(APP_DIR, "CHANGELOG.md")

    if os.path.exists(changelog_path):

        try:

            with open(changelog_path, "r", encoding="utf-8") as f:

                content = f.read()

            pattern = rf'## \[{re.escape(version)}\][^\n]*\n(.*?)(?=\n## \[|\Z)'

            m = re.search(pattern, content, re.DOTALL)

            if m:

                return m.group(1).strip()

        except Exception:

            pass

    return "Bug fixes, performance improvements, and reliability updates."

class UpdateDialog(tk.Toplevel):

    """Modern interactive dialog displaying update details, release notes, and real-time 1-click update progress."""

    def __init__(self, parent, latest_tag, current_ver, release_body, download_url=None, auto_start=False):

        super().__init__(parent)

        self.parent = parent

        self.latest_tag = latest_tag

        self.current_ver = current_ver

        self.release_body = release_body or "Bug fixes and performance improvements."

        if not download_url:

            download_url = f"https://github.com/{GITHUB_REPO}/releases/download/{latest_tag}/Path_OrderSync_Pro.exe"

        self.download_url = download_url

        self.auto_start = auto_start

        self.title(f"Update Available: {latest_tag}")

        self.theme = getattr(parent, "theme", BRAND_THEMES["light"])
        self.theme_name = getattr(parent, "theme_name", "light")

        self.geometry("700x580")
        self.minsize(600, 480)
        self.configure(bg=self.theme["bg_canvas"])
        self.transient(parent)
        self.grab_set()

        # Hide titlebar icon cleanly using a 16x16 transparent .ico
        try:
            import tempfile
            blank_ico = os.path.join(tempfile.gettempdir(), "_posp_blank_title.ico")
            if not os.path.exists(blank_ico):
                Image.new("RGBA", (16, 16), (0, 0, 0, 0)).save(blank_ico, format="ICO")
            self.iconbitmap(blank_ico)
            self.after(40, lambda p=blank_ico: self.iconbitmap(p) if self.winfo_exists() else None)
        except Exception:
            pass

        try:
            x = parent.winfo_x() + (parent.winfo_width() // 2) - 350
            y = parent.winfo_y() + (parent.winfo_height() // 2) - 290
            self.geometry(f"+{max(x, 50)}+{max(y, 50)}")
        except Exception:
            pass

        self._create_widgets()

        if self.auto_start:
            self.after(300, self._start_download)

    def _create_widgets(self):
        t = self.theme
        is_light = (self.theme_name == "light")

        # 1. Top Header Banner
        header = tk.Frame(self, bg=t["bg_card"], bd=1, relief="solid")
        header.pack(side="top", fill="x", padx=16, pady=(14, 10))

        title_box = tk.Frame(header, bg=t["bg_card"])
        title_box.pack(fill="x", padx=14, pady=10)

        tk.Label(title_box, text="🚀", font=("Segoe UI", 24), bg=t["bg_card"], fg=t["secondary"]).pack(side="left", padx=(0, 10))

        text_box = tk.Frame(title_box, bg=t["bg_card"])
        text_box.pack(side="left", fill="x", expand=True)

        tk.Label(text_box, text="A New Update is Ready!", font=("Segoe UI", 13, "bold"), bg=t["bg_card"], fg=t["text_main"]).pack(anchor="w")

        v_lbl = tk.Label(
            text_box,
            text=f"Current: {self.current_ver}   ➔   Latest: {self.latest_tag}",
            font=("Segoe UI", 10),
            bg=t["bg_card"],
            fg=t["text_muted"]
        )
        v_lbl.pack(anchor="w", pady=(2, 0))

        # 2. Bottom Action Buttons Bar (Packed at bottom first so it is NEVER pushed off-screen!)
        self.btn_box = tk.Frame(self, bg=t["bg_canvas"])
        self.btn_box.pack(side="bottom", fill="x", padx=16, pady=(10, 16))

        self.btn_update = tk.Button(
            self.btn_box,
            text="🚀 Update & Restart Now",
            command=self._start_download,
            bg=t["primary"],
            fg=t.get("primary_text", "#ffffff"),
            activebackground=t["primary_hover"],
            activeforeground="#ffffff",
            relief="flat",
            font=("Segoe UI", 11, "bold"),
            cursor="hand2",
            padx=16,
            pady=6
        )
        self.btn_update.pack(side="right", padx=(8, 0))

        self.btn_cancel = tk.Button(
            self.btn_box,
            text="✕ Remind Me Later",
            command=self.destroy,
            bg=t.get("btn_close_bg", "#e2e8f0"),
            fg=t.get("btn_close_fg", "#0f172a"),
            activebackground=t["border"],
            activeforeground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 10),
            cursor="hand2",
            padx=12,
            pady=6
        )
        self.btn_cancel.pack(side="right")

        # 3. Download Progress Area (Packed above btn_box)
        self.progress_frame = tk.Frame(self, bg=t["bg_canvas"])
        self.progress_lbl = tk.Label(self.progress_frame, text="", font=("Segoe UI", 10), bg=t["bg_canvas"], fg=t["primary"])
        self.progress_lbl.pack(anchor="w")

        self.prog_bar = ttk.Progressbar(self.progress_frame, mode="determinate")
        self.prog_bar.pack(fill="x", pady=(2, 0))

        # 4. Release Notes & Feature Guide Card (Takes remaining vertical space in middle)
        card = tk.Frame(self, bg=t["bg_card"], bd=1, relief="solid")
        card.pack(side="top", fill="both", expand=True, padx=16, pady=(0, 6))

        card_header = tk.Frame(card, bg=t["bg_card"])
        card_header.pack(fill="x", padx=14, pady=(10, 4))

        tk.Label(card_header, text="📋 What's New & Feature Guide:", font=("Segoe UI", 11, "bold"), bg=t["bg_card"], fg=t["text_main"]).pack(side="left")

        txt_frame = tk.Frame(card, bg=t["bg_input"])
        txt_frame.pack(fill="both", expand=True, padx=12, pady=(4, 12))

        self.txt = tk.Text(
            txt_frame,
            bg=t["bg_input"],
            fg=t["text_main"],
            insertbackground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 10),
            wrap="word",
            padx=10,
            pady=10
        )
        scroll = tk.Scrollbar(txt_frame, orient="vertical", command=self.txt.yview)
        self.txt.configure(yscrollcommand=scroll.set)
        self.txt.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.txt.insert("1.0", self.release_body.strip())
        self.txt.config(state="disabled")

    def _start_download(self):

        if not self.download_url:

            self.download_url = f"https://github.com/{GITHUB_REPO}/releases/download/{self.latest_tag}/Path_OrderSync_Pro.exe"

        cur_exe = sys.executable

        if not (cur_exe.lower().endswith("path_ordersync_pro.exe") or cur_exe.lower().endswith("qc_batch_loader.exe")):

            webbrowser.open(self.download_url)

            self.destroy()

            return

        self.btn_update.config(state="disabled")

        self.btn_cancel.config(state="disabled")

        self.progress_frame.pack(side="bottom", fill="x", padx=16, pady=(4, 6), before=self.btn_box)

        self.prog_bar["value"] = 0

        self.progress_lbl.config(text=f"Connecting to GitHub to download {self.latest_tag}...")

        threading.Thread(target=self._worker_download, daemon=True).start()

    def _worker_download(self):

        cur_exe = sys.executable

        old_exe = cur_exe + ".old"

        new_exe_tmp = cur_exe + ".tmp"

        try:

            req = urllib.request.Request(self.download_url, headers={"User-Agent": "QC-Batch-Loader-Updater"})

            with urllib.request.urlopen(req, timeout=15) as resp:

                total_len = resp.headers.get("Content-Length")

                total_bytes = int(total_len) if total_len and total_len.isdigit() else 0

                downloaded = 0

                chunk_size = 64 * 1024

                with open(new_exe_tmp, "wb") as out_f:

                    while True:

                        chunk = resp.read(chunk_size)

                        if not chunk:

                            break

                        out_f.write(chunk)

                        downloaded += len(chunk)

                        if total_bytes > 0:

                            pct = int((downloaded / total_bytes) * 100)

                            cur_mb = downloaded / (1024 * 1024)

                            tot_mb = total_bytes / (1024 * 1024)

                            self.after(0, lambda p=pct, c=cur_mb, t=tot_mb: self._update_progress(p, f"Downloading {self.latest_tag}: {p}% ({c:.1f} MB / {t:.1f} MB)..."))

                        else:

                            cur_mb = downloaded / (1024 * 1024)

                            self.after(0, lambda c=cur_mb: self._update_progress(50, f"Downloading {self.latest_tag}: {c:.1f} MB..."))

            if os.path.exists(old_exe):

                try:

                    os.remove(old_exe)

                except Exception:

                    pass

            os.rename(cur_exe, old_exe)

            os.rename(new_exe_tmp, cur_exe)

            self.after(0, self._on_download_complete)

        except Exception as e:

            try:

                if os.path.exists(new_exe_tmp):

                    os.remove(new_exe_tmp)

            except Exception:

                pass

            self.after(0, lambda err=e: self._on_download_error(err))

    def _update_progress(self, pct, label_text):

        self.prog_bar["value"] = pct

        self.progress_lbl.config(text=label_text)

    def _on_download_complete(self):

        cur_exe = sys.executable

        messagebox.showinfo("Update Complete", f"Successfully updated to {self.latest_tag}!\nThe application will now restart with the new version.")

        subprocess.Popen([cur_exe])

        os._exit(0)

    def _on_download_error(self, err):

        self.btn_update.config(state="normal")

        self.btn_cancel.config(state="normal")

        self.progress_lbl.config(text="Download failed.", fg="#ef4444")

        messagebox.showerror("Update Error", f"Failed to complete automatic update:\n{err}")

class WhatsNewDialog(tk.Toplevel):

    """Welcome dialog shown on first launch of a new version to guide user on new capabilities."""

    def __init__(self, parent, version, notes_text=None):

        super().__init__(parent)

        self.parent = parent

        self.version = version

        self.notes_text = notes_text or get_local_version_notes(version)

        self.theme = getattr(parent, "theme", BRAND_THEMES["light"])
        self.theme_name = getattr(parent, "theme_name", "light")

        self.title(f"What's New in {version}")
        self.geometry("700x560")
        self.minsize(580, 440)
        self.configure(bg=self.theme["bg_canvas"])
        self.transient(parent)

        # Hide titlebar icon cleanly using a 1x16 transparent .ico
        try:
            import tempfile
            blank_ico = os.path.join(tempfile.gettempdir(), "_posp_blank_title.ico")
            if not os.path.exists(blank_ico):
                Image.new("RGBA", (16, 16), (0, 0, 0, 0)).save(blank_ico, format="ICO")
            self.iconbitmap(blank_ico)
            self.after(40, lambda p=blank_ico: self.iconbitmap(p) if self.winfo_exists() else None)
        except Exception:
            pass

        try:
            x = parent.winfo_x() + (parent.winfo_width() // 2) - 350
            y = parent.winfo_y() + (parent.winfo_height() // 2) - 280
            self.geometry(f"+{max(x, 50)}+{max(y, 50)}")
        except Exception:
            pass

        self._create_widgets()

    def _create_widgets(self):
        t = self.theme
        is_light = (self.theme_name == "light")

        # 1. Top Header Banner
        header = tk.Frame(self, bg=t["bg_card"], bd=1, relief="solid")
        header.pack(side="top", fill="x", padx=16, pady=(14, 10))

        title_box = tk.Frame(header, bg=t["bg_card"])
        title_box.pack(fill="x", padx=14, pady=12)

        t_lbl = tk.Label(title_box, text=f"Welcome to Path OrderSync Pro {self.version}!", font=("Segoe UI", 12, "bold"), bg=t["bg_card"], fg=t["text_main"])
        t_lbl.pack(anchor="w")

        sub_lbl = tk.Label(title_box, text="Review the latest features, enhancements, and usage guide below.", font=("Segoe UI", 10), bg=t["bg_card"], fg=t["text_muted"])
        sub_lbl.pack(anchor="w", pady=(2, 0))

        # 2. Bottom Action Buttons Bar (Packed at bottom first so it is NEVER pushed off-screen!)
        btn_box = tk.Frame(self, bg=t["bg_canvas"])
        btn_box.pack(side="bottom", fill="x", padx=16, pady=(10, 16))

        ok_btn = tk.Button(
            btn_box,
            text="Got It! (Start QC)",
            command=self.destroy,
            bg=t["primary"],
            fg=t.get("primary_text", "#ffffff"),
            activebackground=t["primary_hover"],
            activeforeground="#ffffff",
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            padx=18,
            pady=7
        )
        ok_btn.pack(side="right")

        # 3. Release Notes Text Card (Expands in middle)
        card = tk.Frame(self, bg=t["bg_card"], bd=1, relief="solid")
        card.pack(side="top", fill="both", expand=True, padx=16, pady=4)

        txt_frame = tk.Frame(card, bg=t["bg_input"])
        txt_frame.pack(fill="both", expand=True, padx=12, pady=12)

        txt = tk.Text(
            txt_frame,
            bg=t["bg_input"],
            fg=t["text_main"],
            insertbackground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 10),
            wrap="word",
            padx=14,
            pady=12,
            spacing1=2,
            spacing2=2,
            spacing3=2
        )

        scroll = tk.Scrollbar(txt_frame, orient="vertical", command=txt.yview)

        txt.configure(yscrollcommand=scroll.set)

        txt.pack(side="left", fill="both", expand=True)

        scroll.pack(side="right", fill="y")

        # Configure clean typography & color tags
        txt.tag_configure("h_section", font=("Segoe UI", 11, "bold"), foreground=t["primary"] if is_light else t["secondary"], spacing1=6, spacing3=8)
        txt.tag_configure("bullet_lead", font=("Segoe UI", 10, "bold"), foreground=t["text_main"], lmargin1=8, lmargin2=22, spacing1=6, spacing3=2)
        txt.tag_configure("bullet_body", font=("Segoe UI", 10), foreground=t["text_main"], lmargin1=8, lmargin2=22, spacing1=2, spacing3=2)
        txt.tag_configure("sub_bullet", font=("Segoe UI", 9), foreground=t["text_muted"], lmargin1=24, lmargin2=38, spacing1=2, spacing3=3)
        txt.tag_configure("bold", font=("Segoe UI", 10, "bold"), foreground=t["text_main"])
        txt.tag_configure("sub_bold", font=("Segoe UI", 9, "bold"), foreground=t["text_main"])
        txt.tag_configure("code", font=("Consolas", 9, "bold"), foreground=t["primary"] if is_light else "#7bb5ef", background="#F1F5F9" if is_light else "#1e293b")

        def _insert_inline(text_str, base_tag, bold_tag="bold"):
            # Parse inline **bold** and `code` spans cleanly without leaving raw markdown symbols
            pattern = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`)")
            pos = 0
            for m in pattern.finditer(text_str):
                if m.start() > pos:
                    txt.insert("end", text_str[pos:m.start()], base_tag)
                tok = m.group(0)
                if tok.startswith("**") and tok.endswith("**"):
                    inner = tok[2:-2]
                    # Handle nested `code` inside **bold**
                    if "`" in inner:
                        _insert_inline(inner, bold_tag, bold_tag=bold_tag)
                    else:
                        txt.insert("end", inner, bold_tag)
                elif tok.startswith("`") and tok.endswith("`"):
                    txt.insert("end", f" {tok[1:-1]} ", (base_tag, "code"))
                pos = m.end()
            if pos < len(text_str):
                txt.insert("end", text_str[pos:], base_tag)

        for raw_line in (self.notes_text or "").splitlines():
            stripped = raw_line.strip()
            if not stripped or stripped == "---":
                continue
            if stripped.startswith("### "):
                heading_txt = stripped[4:].strip().rstrip(":")
                txt.insert("end", f"{heading_txt}\n", "h_section")
            elif raw_line.startswith("  - ") or raw_line.startswith("    - "):
                body = stripped[2:].strip()
                txt.insert("end", "◦  ", "sub_bullet")
                _insert_inline(body, "sub_bullet", bold_tag="sub_bold")
                txt.insert("end", "\n", "sub_bullet")
            elif stripped.startswith("- "):
                body = stripped[2:].strip()
                txt.insert("end", "•  ", "bullet_lead")
                _insert_inline(body, "bullet_body", bold_tag="bold")
                txt.insert("end", "\n", "bullet_body")
            else:
                _insert_inline(stripped, "bullet_body", bold_tag="bold")
                txt.insert("end", "\n", "bullet_body")

        txt.config(state="disabled")

def check_for_updates(parent=None, silent=True):

    """Checks GitHub Releases for new updates respecting UPDATE_CHANNEL ('stable' vs 'dev')."""

    def _worker():

        try:
            channel = globals().get("UPDATE_CHANNEL", "stable")
            is_dev_channel = (str(channel).lower() == "dev")
            api_url = (
                f"https://api.github.com/repos/{GITHUB_REPO}/releases?per_page=10"
                if is_dev_channel
                else f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
            )

            req = urllib.request.Request(

                api_url,

                headers={"User-Agent": "QC-Batch-Loader-Updater"}

            )

            data = None

            try:

                with urllib.request.urlopen(req, timeout=8) as resp:

                    raw_json = json.loads(resp.read().decode("utf-8"))
                    if is_dev_channel and isinstance(raw_json, list):
                        best_rel = None
                        best_ver = (0, 0, 0)
                        for rel in raw_json:
                            if rel.get("draft"):
                                continue
                            t_name = str(rel.get("tag_name", "")).strip()
                            v_tup = parse_version_tuple(t_name)
                            if v_tup > best_ver:
                                best_ver = v_tup
                                best_rel = rel
                        data = best_rel
                    elif isinstance(raw_json, dict):
                        data = raw_json

            except Exception:

                pass

            latest_tag = data.get("tag_name", "").strip() if data else ""

            download_url = None

            release_body = ""

            if latest_tag and data:

                for asset in data.get("assets", []):

                    if asset.get("name") in ["Path_OrderSync_Pro.exe", "QC_Batch_Loader.exe"]:

                        download_url = asset.get("browser_download_url")

                        break

                release_body = data.get("body", "Bug fixes and performance improvements.")

            cur_ver = parse_version_tuple(CURRENT_VERSION)

            latest_ver = parse_version_tuple(latest_tag) if latest_tag else (0, 0, 0)

            # Fallback: Check raw branch app.py only if API failed to return a valid release asset
            fallback_branch = "Development" if is_dev_channel else "main"
            if not latest_tag or not download_url:

                try:

                    raw_req = urllib.request.Request(

                        f"https://raw.githubusercontent.com/{GITHUB_REPO}/{fallback_branch}/app.py",

                        headers={"User-Agent": "QC-Batch-Loader-Updater"}

                    )

                    with urllib.request.urlopen(raw_req, timeout=6) as raw_resp:

                        raw_code = raw_resp.read().decode("utf-8")

                    for rline in raw_code.splitlines()[:165]:

                        if rline.strip().startswith("CURRENT_VERSION"):

                            parts = rline.split("=")

                            if len(parts) == 2:

                                remote_v = parts[1].strip().strip('"').strip("'")

                                if parse_version_tuple(remote_v) > cur_ver:

                                    latest_tag = remote_v

                                    latest_ver = parse_version_tuple(remote_v)

                                    download_url = f"https://github.com/{GITHUB_REPO}/raw/{fallback_branch}/Path_OrderSync_Pro.exe"

                                    release_body = f"🚀 Path OrderSync Pro {latest_tag}\n\nDownloaded directly from the official GitHub repository {fallback_branch} branch."

                                    break

                except Exception:

                    pass

            if latest_ver <= cur_ver:

                if not silent and parent:

                    def _show_up_to_date():

                        ans = messagebox.askyesno(

                            "Up to Date",

                            f"You are using the latest version ({CURRENT_VERSION})!\n\nWould you like to review the What's New guide for this version?"

                        )

                        if ans:

                            WhatsNewDialog(parent, CURRENT_VERSION)

                    parent.after(0, _show_up_to_date)

                return

            if not download_url:

                if not silent and parent:

                    parent.after(0, lambda: messagebox.showwarning("Update Available", f"Version {latest_tag} is available on GitHub, but executable asset is not attached."))

                return

            if parent:

                parent.after(0, lambda: parent._show_update_available(latest_tag, release_body, download_url, silent))

        except Exception as e:

            if not silent and parent:

                parent.after(0, lambda: messagebox.showerror("Update Check Failed", f"Could not check for updates:\n{e}"))

    threading.Thread(target=_worker, daemon=True).start()

def auto_detect_dropbox_path():

    candidate_json_paths = [

        os.path.join(os.environ.get("LOCALAPPDATA", ""), "Dropbox", "info.json"),

        os.path.join(os.environ.get("APPDATA", ""), "Dropbox", "info.json"),

    ]

    for json_path in candidate_json_paths:

        if os.path.exists(json_path):

            try:

                with open(json_path, "r", encoding="utf-8") as f:

                    data = json.load(f)

                for account_type in ["business", "personal"]:

                    acc = data.get(account_type)

                    if isinstance(acc, dict):

                        if "root_path" in acc and os.path.isdir(acc["root_path"]):

                            return acc["root_path"]

                        if "path" in acc and os.path.isdir(acc["path"]):

                            return acc["path"]

            except Exception:

                pass

    user_profile = os.environ.get("USERPROFILE", os.path.expanduser("~"))

    if os.path.isdir(user_profile):

        try:

            for entry in os.listdir(user_profile):

                full_p = os.path.join(user_profile, entry)

                if os.path.isdir(full_p) and "dropbox" in entry.lower():

                    return full_p

        except Exception:

            pass

    return os.path.join(user_profile, "Dropbox")

DEFAULT_DROPBOX_PATH = auto_detect_dropbox_path()
DEFAULT_FTP_PATH = r"\\192.168.2.127\Dropbox-SSD\order"
FTP_PATH_PRESETS = [
    r"\\192.168.2.127\Dropbox-SSD\order",
    r"\\Synology-NAS\Dropbox-SSD\order"
]

def load_config():

    detected_path = auto_detect_dropbox_path()

    cfg = {
        "dropbox_path": detected_path,
        "last_seen_version": CURRENT_VERSION,
        "ftp_path": DEFAULT_FTP_PATH,
        "ftp_enabled": True
    }

    if os.path.exists(CONFIG_FILE):

        try:

            with open(CONFIG_FILE, "r", encoding="utf-8") as f:

                loaded = json.load(f)

                if isinstance(loaded, dict):

                    cfg.update(loaded)

                    if not cfg.get("dropbox_path") or not os.path.isdir(cfg.get("dropbox_path")):

                        cfg["dropbox_path"] = detected_path

                    if not cfg.get("ftp_path"):
                        cfg["ftp_path"] = DEFAULT_FTP_PATH
                    if "ftp_enabled" not in cfg:
                        cfg["ftp_enabled"] = True

        except Exception:

            pass

    return cfg

def save_config(cfg):

    try:

        with open(CONFIG_FILE, "w", encoding="utf-8") as f:

            json.dump(cfg, f, indent=2)

    except Exception:

        pass

def normalize_order_id(s):

    """Normalizes an Order ID for ultra-fast, robust matching across all vendors."""

    if not s:

        return ""

    c = re.sub(r"^#\s*", "", str(s)).strip()

    c = re.sub(r"\s*\([^)]*\)", "", c).strip()

    c = re.split(r"[-_]", c)[0].strip()

    return c.lower()

def format_order_id_display(s):

    """Formats an Order ID cleanly with a single leading # and space for Treeview display."""

    if not s:

        return ""

    clean = str(s).strip().lstrip("#").strip()

    return f" #{clean}"

def build_vendor_index(base_path, selected_vendors=None):

    """

    Builds a lightning-fast in-memory map of clean order IDs to vendor locations:

    {

        clean_order_id: [

            {

                "vendor": vendor,

                "folder_name": entry_name,

                "order_dir": full_order_dir

            }, ...

        ]

    }

    Scans thousands of orders across selected vendors in ~15 milliseconds.

    """

    index = {}

    if not base_path or not os.path.isdir(base_path):

        return index

    try:

        vendors = [

            d for d in os.listdir(base_path)

            if not d.startswith(".") and os.path.isdir(os.path.join(base_path, d))

        ]

    except Exception:

        return index

    if selected_vendors:

        vendors = [d for d in vendors if d in selected_vendors]

    for vendor in vendors:

        v_dir = os.path.join(base_path, vendor)

        try:

            entries = os.listdir(v_dir)

        except Exception:

            continue

        for entry in entries:

            clean = normalize_order_id(entry)

            if not clean:

                continue

            if clean not in index:

                index[clean] = []

            index[clean].append({

                "vendor": vendor,

                "folder_name": entry,

                "order_dir": os.path.join(v_dir, entry)

            })

    return index

def build_ftp_index(ftp_root):
    """
    Builds an in-memory index of all orders found in the FTP/Synology NAS directory.
    Scans depth 1 (direct order folders) and depth 2 (batch/account subdirectories) in parallel.
    Returns dict: clean_order_id -> folder_path
    """
    index = {}
    if not ftp_root or not os.path.isdir(ftp_root):
        return index
    depth1_dirs = []
    try:
        for entry in os.scandir(ftp_root):
            if not entry.is_dir():
                continue
            name = entry.name
            clean = normalize_order_id(name)
            # Depth 1: If entry itself is an order folder (e.g. #459186 or 459186)
            if name.startswith("#") or (clean and clean.isdigit() and len(clean) <= 8):
                index[clean] = entry.path
            depth1_dirs.append(entry.path)
    except Exception:
        return index

    def _scan_depth2(dir_path):
        found = []
        try:
            for sub in os.scandir(dir_path):
                if sub.is_dir():
                    s_clean = normalize_order_id(sub.name)
                    if s_clean:
                        found.append((s_clean, sub.path))
        except Exception:
            pass
        return found

    if depth1_dirs:
        try:
            with ThreadPoolExecutor(max_workers=12) as pool:
                for sub_items in pool.map(_scan_depth2, depth1_dirs):
                    for s_clean, s_path in sub_items:
                        index[s_clean] = s_path
        except Exception:
            pass
    return index

def resolve_target_folder(order_dir):

    """Checks if order folder has a 'Completed' or 'Complete' subfolder."""

    if not os.path.isdir(order_dir):

        return order_dir

    for sub in ["Completed", "Complete", "completed", "complete"]:

        c_sub = os.path.join(order_dir, sub)

        if os.path.isdir(c_sub):

            return c_sub

    return order_dir

def collect_folder_files(target_dir):

    """Collects file paths and total size in bytes."""

    files = []

    total_size = 0

    if not os.path.isdir(target_dir):

        return files, 0

    try:

        for root, _, fs in os.walk(target_dir):

            for f in fs:

                fp = os.path.join(root, f)

                files.append(fp)

                try:

                    total_size += os.path.getsize(fp)

                except Exception:

                    pass

    except Exception:

        pass

    return files, total_size

def _hydrate_single_file(fp, chunk_callback=None, pause_event=None, stop_check=None):

    """Streams the file in chunks to ensure 100% complete local hydration without Photoshop hanging."""

    try:

        kernel32 = ctypes.windll.kernel32 if hasattr(ctypes, "windll") else None

        if kernel32:

            attrs = kernel32.GetFileAttributesW(fp)

            if attrs != -1 and not (attrs & FILE_ATTRIBUTE_RECALL_ON_DATA_ACCESS) and not (attrs & FILE_ATTRIBUTE_OFFLINE):

                if chunk_callback:

                    try:

                        sz = os.path.getsize(fp)

                        chunk_callback(sz)

                    except Exception:

                        pass

                return True

        with open(fp, "rb") as fh:

            chunk_size = 128 * 1024  # 128 KB chunks for granular, smooth real-time decimal progress

            while True:
                if stop_check and stop_check():
                    return False
                if pause_event:
                    if hasattr(pause_event, "wait"):
                        pause_event.wait()
                    elif callable(pause_event):
                        pause_event()

                chunk = fh.read(chunk_size)

                if not chunk:
                    break

                if stop_check and stop_check():
                    return False
                if pause_event:
                    if hasattr(pause_event, "wait"):
                        pause_event.wait()
                    elif callable(pause_event):
                        pause_event()

                if chunk_callback:

                    try:

                        res = chunk_callback(len(chunk))

                        if res is False:

                            return False

                    except Exception:

                        pass

        return True

    except Exception:

        return False

def free_up_space_cfapi(folder_path):
    """
    Reverts folder and all its contents back to Online-Only (0 bytes on disk)
    using the exact native Windows Explorer / Dropbox context menu action ("Make online-only" / "Free up space").
    Guarantees literal path handling without '#' comment truncation via an isolated .ps1 script.
    """
    if not folder_path or not os.path.exists(folder_path):
        return False

    shell32 = getattr(ctypes, "windll", None) and getattr(ctypes.windll, "shell32", None)

    order_root = folder_path
    base_name = os.path.basename(os.path.normpath(folder_path)).lower()
    if base_name in ["completed", "complete"]:
        parent_candidate = os.path.dirname(folder_path)
        if os.path.isdir(parent_candidate):
            order_root = parent_candidate

    sys_root = os.environ.get("SystemRoot", r"C:\Windows")
    ps_bin = os.path.join(sys_root, "System32", "WindowsPowerShell", "v1.0", "powershell.exe")
    if not os.path.isfile(ps_bin):
        ps_bin = "powershell.exe"

    # 1. Native Windows Attribute Pass (-P +U to unpin)
    try:
        cmd_attr = f'attrib -P +U "{folder_path}\\*.*" /s & attrib -P +U "{folder_path}" /d'
        if order_root != folder_path:
            cmd_attr += f' & attrib -P +U "{order_root}\\*.*" /s & attrib -P +U "{order_root}" /d'
        subprocess.run(cmd_attr, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

    # 2. Native Windows Shell Context Menu Verb Invoker
    # Executes the exact same action as Right-Click -> "Make online-only" / "Free up space" in File Explorer
    ps1_code = f"""$ErrorActionPreference = 'SilentlyContinue'

function Invoke-MakeOnline($itemPath) {{
    if (-not (Test-Path -LiteralPath $itemPath)) {{ return }}
    $parent = [System.IO.Path]::GetDirectoryName($itemPath)
    $leaf = [System.IO.Path]::GetFileName($itemPath)
    $shell = New-Object -ComObject Shell.Application
    $folder = $shell.Namespace($parent)
    if (-not $folder) {{ return }}
    $item = $folder.ParseName($leaf)
    if (-not $item) {{ return }}
    foreach ($v in $item.Verbs()) {{
        $name = $v.Name.Replace('&', '').Trim()
        if ($name -match '(?i)free up space|make online|online-only|smart sync|online') {{
            $v.DoIt()
            break
        }}
    }}
}}

Invoke-MakeOnline '{order_root}'
Invoke-MakeOnline '{folder_path}'

# Also invoke directly on all files inside folder_path
Get-ChildItem -LiteralPath '{folder_path}' -File -Recurse -ErrorAction SilentlyContinue | ForEach-Object {{
    Invoke-MakeOnline $_.FullName
}}
"""
    try:
        temp_dir = os.environ.get("TEMP", os.path.dirname(folder_path))
        temp_ps1 = os.path.join(temp_dir, f"_make_online_{int(time.time()*1000)}.ps1")
        with open(temp_ps1, "w", encoding="utf-8") as f:
            f.write(ps1_code)

        cmd = f'"{ps_bin}" -NoProfile -ExecutionPolicy Bypass -File "{temp_ps1}"'
        subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
        try:
            os.remove(temp_ps1)
        except Exception:
            pass
    except Exception:
        pass

    # 3. Explorer Icon Refresh Notification
    if shell32 and hasattr(shell32, "SHChangeNotify"):
        try:
            # SHCNE_UPDATEDIR = 0x00001000, SHCNF_PATHW = 0x0005
            shell32.SHChangeNotify(0x00001000, 0x0005, folder_path, None)
            if order_root != folder_path:
                shell32.SHChangeNotify(0x00001000, 0x0005, order_root, None)
        except Exception:
            pass

    return True

# -*- coding: utf-8 -*-

import os

import sys

import re

import json

import threading

import subprocess

from concurrent.futures import ThreadPoolExecutor

import tkinter as tk

from tkinter import ttk, messagebox, filedialog

def get_all_changelog_releases():

    """Parses CHANGELOG.md for all release entries."""

    releases = []

    changelog_path = os.path.join(APP_DIR, "CHANGELOG.md")

    if os.path.exists(changelog_path):

        try:

            with open(changelog_path, "r", encoding="utf-8") as f:

                content = f.read()

            pattern = r'## \[([^\]]+)\](?:\s*-\s*([^\n]+))?\n(.*?)(?=\n## \[|\Z)'

            matches = re.findall(pattern, content, re.DOTALL)

            for tag, date_str, body in matches:

                releases.append({

                    "version": tag.strip(),

                    "date": date_str.strip() if date_str else "N/A",

                    "notes": body.strip()

                })

        except Exception:

            pass

    if not releases:

        releases.append({

            "version": CURRENT_VERSION,

            "date": "2026-11-04",

            "notes": "Smart Batch Order Sync & Space Optimizer with high-speed multi-vendor engine."

        })

    return releases

class NotificationCenterDialog(tk.Toplevel):

    """

    Notification & Update Center displaying current version, update notifications,

    and date-based release history with formatted changelogs.

    """

    def __init__(self, parent, available_update=None):

        super().__init__(parent)

        self.parent = parent

        self.available_update = available_update

        self.title("🔔 Notification & Update Center")

        self.geometry("740x580")

        self.minsize(620, 480)

        self.theme_name = getattr(parent, "theme_name", "light")
        self.theme = getattr(parent, "theme", BRAND_THEMES[self.theme_name])

        t = self.theme

        self.configure(bg=t["bg_canvas"])

        self.transient(parent)

        self.grab_set()

        try:

            x = parent.winfo_x() + (parent.winfo_width() // 2) - 370

            y = parent.winfo_y() + (parent.winfo_height() // 2) - 290

            self.geometry(f"+{max(x, 50)}+{max(y, 50)}")

        except Exception:

            pass

        self._create_widgets()

    def _create_widgets(self):

        t = self.theme

        # 1. Top Header

        top_frame = tk.Frame(self, bg=t["bg_card"], bd=1, relief="solid")

        top_frame.pack(fill="x", padx=16, pady=(14, 10))

        h_box = tk.Frame(top_frame, bg=t["bg_card"])

        h_box.pack(fill="x", padx=14, pady=12)

        tk.Label(h_box, text="🔔", font=("Segoe UI", 22), bg=t["bg_card"], fg="#f59e0b").pack(side="left", padx=(0, 10))

        info_box = tk.Frame(h_box, bg=t["bg_card"])

        info_box.pack(side="left", fill="x", expand=True)

        tk.Label(info_box, text="Notification & Update Center", font=("Segoe UI", 13, "bold"), bg=t["bg_card"], fg=t["text_main"]).pack(anchor="w")

        tk.Label(

            info_box,

            text=f"App: {APP_NAME}  |  Current Version: {CURRENT_VERSION}",

            font=("Segoe UI", 9),

            bg=t["bg_card"],

            fg=t["text_muted"]

        ).pack(anchor="w", pady=(2, 0))

        close_btn = tk.Button(
            h_box,
            text="✕ Close",
            command=self.destroy,
            bg=t.get("btn_close_bg", "#e2e8f0"),
            fg=t.get("btn_close_fg", "#0f172a"),
            activebackground=t["border"],
            activeforeground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=12,
            pady=4
        )
        close_btn.pack(side="right")

        # 2. Update Banner Card (if update available)

        if self.available_update:

            tag = self.available_update.get("tag", "New Version")

            banner = tk.Frame(self, bg="#1e3a5f", bd=1, relief="solid")

            banner.pack(fill="x", padx=16, pady=(0, 10))

            b_inner = tk.Frame(banner, bg="#1e3a5f")

            b_inner.pack(fill="x", padx=14, pady=10)

            tk.Label(b_inner, text="🚀", font=("Segoe UI", 18), bg="#1e3a5f", fg="#38bdf8").pack(side="left", padx=(0, 10))

            b_txt = tk.Frame(b_inner, bg="#1e3a5f")

            b_txt.pack(side="left", fill="x", expand=True)

            tk.Label(b_txt, text=f"Update Ready: {tag}", font=("Segoe UI", 11, "bold"), bg="#1e3a5f", fg="#38bdf8").pack(anchor="w")

            tk.Label(b_txt, text="A new version with performance and feature improvements is ready to install.", font=("Segoe UI", 8), bg="#1e3a5f", fg="#cbd5e1").pack(anchor="w")

            up_btn = tk.Button(

                b_inner,

                text="🚀 Install Update",

                command=self._confirm_install_update,

                bg="#0284c7",

                fg="white",

                activebackground="#0369a1",

                activeforeground="white",

                relief="flat",

                font=("Segoe UI", 9, "bold"),

                cursor="hand2",

                padx=12,

                pady=6

            )

            up_btn.pack(side="right")

        # 3. Release History Card

        card = tk.Frame(self, bg=t["bg_card"], bd=1, relief="solid")

        card.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        card_title = tk.Frame(card, bg=t["bg_card"])

        card_title.pack(fill="x", padx=14, pady=(10, 6))

        tk.Label(card_title, text="📋 Release History & Feature Changelogs by Date:", font=("Segoe UI", 10, "bold"), bg=t["bg_card"], fg=t["text_main"]).pack(side="left")

        txt_frame = tk.Frame(card, bg=t["bg_input"])

        txt_frame.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        txt = tk.Text(

            txt_frame,

            bg=t["bg_input"],

            fg=t["text_main"],

            insertbackground="#ffffff",

            relief="flat",

            font=("Segoe UI", 9),

            wrap="word",

            padx=12,

            pady=12

        )

        scroll = tk.Scrollbar(txt_frame, orient="vertical", command=txt.yview)

        txt.configure(yscrollcommand=scroll.set)

        txt.pack(side="left", fill="both", expand=True)

        scroll.pack(side="right", fill="y")

        txt.tag_configure("ver_header", font=("Segoe UI", 11, "bold"), foreground=t["secondary"], spacing1=10, spacing3=4)

        txt.tag_configure("date_badge", font=("Segoe UI", 8), foreground=t["text_muted"])

        txt.tag_configure("section", font=("Segoe UI", 9, "bold"), foreground=t["success"], spacing1=6, spacing3=2)

        txt.tag_configure("bullet", font=("Segoe UI", 9), foreground="#e2e8f0", lmargin1=16, lmargin2=28)

        releases = get_all_changelog_releases()

        for rel in releases:

            v = rel.get("version", "")

            d = rel.get("date", "")

            notes = rel.get("notes", "")

            txt.insert(tk.END, f"📦 Release {v}   ", "ver_header")

            txt.insert(tk.END, f"📅 {d}\n", "date_badge")

            lines = notes.splitlines()

            for line in lines:

                sline = line.strip()

                if not sline:

                    txt.insert(tk.END, "\n")

                elif sline.startswith("### "):

                    txt.insert(tk.END, f"{sline[4:]}\n", "section")

                elif sline.startswith("- **") or sline.startswith("* **"):

                    txt.insert(tk.END, f"• {sline[2:]}\n", "bullet")

                elif sline.startswith("- ") or sline.startswith("* "):

                    txt.insert(tk.END, f"    {sline[2:]}\n", "bullet")

                else:

                    txt.insert(tk.END, f"{sline}\n", "bullet")

            txt.insert(tk.END, "\n" + "─" * 60 + "\n\n")

        txt.config(state="disabled")

    def _confirm_install_update(self):

        if not self.available_update:

            return

        tag = self.available_update.get("tag", "latest")

        confirm = messagebox.askyesno(

            "Confirm Update",

            f"Do you want to update Path OrderSync Pro to {tag} now?\n\n"

            f"The application will download the update and automatically restart.",

            parent=self

        )

        if confirm:

            self.destroy()

            d_url = self.available_update.get("download_url") or self.available_update.get("url") or f"https://github.com/{GITHUB_REPO}/releases/download/{tag}/Path_OrderSync_Pro.exe"

            UpdateDialog(

                self.parent,

                tag,

                CURRENT_VERSION,

                self.available_update.get("body", ""),

                d_url,

                auto_start=True

            )

class LocalCleanDialog(tk.Toplevel):

    """

    Dedicated tool for discovering and releasing physical local disk space taken by QC orders.

    Lists hydrated orders with checkboxes, allowing single or batch cloud-offloading.

    """

    def __init__(self, parent):

        super().__init__(parent)

        self.parent = parent

        self.title("🧹 Local Storage Clean & Free Space Optimizer")

        self.geometry("980x620")

        self.minsize(820, 500)

        self.theme_name = getattr(parent, "theme_name", "light")
        self.theme = getattr(parent, "theme", BRAND_THEMES[self.theme_name])
        self.config_data = getattr(parent, "config_data", {})

        t = self.theme

        self.configure(bg=t["bg_canvas"])

        self.transient(parent)

        self.grab_set()

        try:

            x = parent.winfo_x() + (parent.winfo_width() // 2) - 490

            y = parent.winfo_y() + (parent.winfo_height() // 2) - 310

            self.geometry(f"+{max(x, 50)}+{max(y, 50)}")

        except Exception:

            pass

        self.search_var = tk.StringVar(value="")

        self.path_var = tk.StringVar(value=self.config_data.get("dropbox_path") or DEFAULT_DROPBOX_PATH)

        self.selected_keys = set()

        self.local_items = {}

        self.master_checked = False

        self._create_widgets()

        self._load_local_orders()

    def _create_widgets(self):

        t = self.theme

        # 1. Top Header

        top_frame = tk.Frame(self, bg=t["bg_canvas"])

        top_frame.pack(fill="x", padx=16, pady=(12, 6))

        title_lbl = tk.Label(
            top_frame,
            text="🧹 Local Storage Clean & Free Space",
            font=("Segoe UI", 13, "bold"),
            bg=t["bg_canvas"],
            fg=t["primary"] if self.theme_name == "light" else t["success"]
        )
        title_lbl.pack(side="left")

        sub_lbl = tk.Label(
            top_frame,
            text="Only hydrated orders consuming physical hard drive space are listed here.",
            font=("Segoe UI", 10),
            bg=t["bg_canvas"],
            fg=t["text_muted"]
        )
        sub_lbl.pack(side="left", padx=10, pady=(3, 0))

        close_btn = tk.Button(
            top_frame,
            text="✕ Close",
            command=self.destroy,
            bg=t.get("btn_close_bg", "#e2e8f0"),
            fg=t.get("btn_close_fg", "#0f172a"),
            activebackground=t["border"],
            activeforeground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=12,
            pady=4
        )
        close_btn.pack(side="right")

        # 2. Control Bar (Search, Select All, Stats)
        ctrl_card = tk.Frame(self, bg=t["bg_card"], bd=1, relief="solid")
        ctrl_card.pack(fill="x", padx=16, pady=4)

        sel_box = tk.Frame(ctrl_card, bg=t["bg_card"])
        sel_box.pack(side="left", padx=10, pady=6)

        btn_all = tk.Button(
            sel_box,
            text="☑ Select All",
            command=self._select_all,
            bg=t.get("btn_close_bg", "#e2e8f0"),
            fg=t.get("btn_close_fg", "#0f172a"),
            activebackground=t["border"],
            activeforeground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=10,
            pady=3
        )
        btn_all.pack(side="left", padx=(0, 4))

        btn_none = tk.Button(
            sel_box,
            text="☐ Deselect All",
            command=self._deselect_all,
            bg=t.get("btn_close_bg", "#e2e8f0"),
            fg=t.get("btn_close_fg", "#0f172a"),
            activebackground=t["border"],
            activeforeground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 9),
            cursor="hand2",
            padx=10,
            pady=3
        )
        btn_none.pack(side="left")

        # Search Bar

        search_box = tk.Frame(ctrl_card, bg=t["bg_card"])

        search_box.pack(side="left", padx=16, pady=6)

        tk.Label(search_box, text="🔍 Search:", bg=t["bg_card"], fg=t["text_muted"], font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 4))

        self.search_entry = tk.Entry(

            search_box,

            textvariable=self.search_var,

            bg=t["bg_input"],

            fg=t["text_main"],

            insertbackground="#ffffff",

            relief="flat",

            font=("Segoe UI", 9),

            width=18

        )

        self.search_entry.pack(side="left", ipady=2)

        self.search_entry.bind("<KeyRelease>", lambda e: self._render_rows())

        # Stats Label

        self.stats_lbl = tk.Label(

            ctrl_card,

            text="Local Orders: 0 | Selected: 0 B",

            bg=t["bg_card"],

            fg=t["success"],

            font=("Segoe UI", 9, "bold")

        )

        self.stats_lbl.pack(side="right", padx=12, pady=6)

        # 3. Table (Treeview)

        tree_frame = tk.Frame(self, bg=t["bg_input"])

        tree_frame.pack(fill="both", expand=True, padx=16, pady=4)

        columns = ("sel", "order_id", "vendor", "files", "size", "path", "date")

        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="extended")

        self.tree.heading("sel", text="☐", command=self._toggle_master_checkbox)

        self.tree.heading("order_id", text="Order ID")

        self.tree.heading("vendor", text="Vendor")

        self.tree.heading("files", text="Files")

        self.tree.heading("size", text="Disk Size")

        self.tree.heading("path", text="Folder Location")

        self.tree.heading("date", text="Downloaded Date")

        self.tree.column("sel", width=36, anchor="center")

        self.tree.column("order_id", width=105, anchor="w")

        self.tree.column("vendor", width=125, anchor="w")

        self.tree.column("files", width=65, anchor="center")

        self.tree.column("size", width=95, anchor="center")

        self.tree.column("path", width=300, anchor="w")

        self.tree.column("date", width=150, anchor="center")

        tree_scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)

        self.tree.configure(yscrollcommand=tree_scroll.set)

        self.tree.pack(side="left", fill="both", expand=True)

        tree_scroll.pack(side="right", fill="y")

        self.tree.bind("<Button-1>", self._on_tree_click)

        self.tree.bind("<space>", lambda e: self._toggle_selected_rows())

        # 4. Action Buttons Bar

        btn_bar = tk.Frame(self, bg=t["bg_canvas"])

        btn_bar.pack(fill="x", padx=16, pady=(8, 12))

        open_btn = tk.Button(

            btn_bar,

            text="📂 Open Selected Folder",

            command=self._open_selected_folder,

            bg=t["border"],

            fg="white",

            relief="flat",

            font=("Segoe UI", 9),

            cursor="hand2",

            padx=12,

            pady=5

        )

        open_btn.pack(side="left")

        rescan_btn = tk.Button(

            btn_bar,

            text="🔄 Rescan Local Storage",

            command=self._load_local_orders,

            bg=t["border"],

            fg="white",

            relief="flat",

            font=("Segoe UI", 9),

            cursor="hand2",

            padx=12,

            pady=5

        )

        rescan_btn.pack(side="left", padx=8)

        self.btn_free = tk.Button(

            btn_bar,

            text="☁ Make Online (Free Space)",

            command=self._make_selected_online,

            bg="#0284c7",

            fg="white",

            activebackground="#0369a1",

            activeforeground="white",

            relief="flat",

            font=("Segoe UI", 9, "bold"),

            cursor="hand2",

            padx=16,

            pady=5

        )

        self.btn_free.pack(side="right")

    def _load_local_orders(self):

        hist = load_history()

        self.local_items.clear()

        self.selected_keys.clear()

        for key, item in hist.items():

            if item.get("status") == "local":

                p = item.get("path")

                sz = item.get("size_bytes", 0)

                if not sz and p and os.path.isdir(p):

                    sz = get_folder_size_bytes(p)

                    item["size_bytes"] = sz

                self.local_items[key] = item

        self._render_rows()

    def _render_rows(self):

        self.tree.delete(*self.tree.get_children())

        query = self.search_var.get().strip().lower()

        total_bytes = 0

        selected_bytes = 0

        for key, item in self.local_items.items():

            oid = str(item.get("order_id", "")).strip()

            vendor = str(item.get("vendor", "")).strip()

            p = str(item.get("path", "")).strip()

            files = str(item.get("files", 0))

            sz = item.get("size_bytes", 0)

            date_str = str(item.get("downloaded_at", item.get("last_updated", "N/A")))

            total_bytes += sz

            is_sel = key in self.selected_keys

            if is_sel:

                selected_bytes += sz

            if query:

                text_blob = f"{oid} {vendor} {p}".lower()

                if query not in text_blob:

                    continue

            chk = "☑" if is_sel else "☐"

            vals = (chk, f"#{oid}", vendor, files, format_bytes(sz), p, date_str)

            self.tree.insert("", "end", iid=key, values=vals)

        sel_count = len(self.selected_keys)

        tot_count = len(self.local_items)

        self.stats_lbl.config(

            text=f"Local Orders: {tot_count} ({format_bytes(total_bytes)}) | Selected: {sel_count} ({format_bytes(selected_bytes)})"

        )

        self.btn_free.config(

            text=f"☁ Free Up {format_bytes(selected_bytes)} ({sel_count} Orders)" if sel_count > 0 else "☁ Make Online (Free Space)"

        )

    def _toggle_master_checkbox(self):

        self.master_checked = not self.master_checked

        if self.master_checked:

            self.selected_keys = set(self.local_items.keys())

        else:

            self.selected_keys.clear()

        self.tree.heading("sel", text="☑" if self.master_checked else "☐")

        self._render_rows()

    def _select_all(self):

        self.selected_keys = set(self.local_items.keys())

        self.master_checked = True

        self.tree.heading("sel", text="☑")

        self._render_rows()

    def _deselect_all(self):

        self.selected_keys.clear()

        self.master_checked = False

        self.tree.heading("sel", text="☐")

        self._render_rows()

    def _on_tree_click(self, event):

        col = self.tree.identify_column(event.x)

        row_id = self.tree.identify_row(event.y)

        if not row_id:

            return

        if col == "#1":

            if row_id in self.selected_keys:

                self.selected_keys.remove(row_id)

            else:

                self.selected_keys.add(row_id)

            self._render_rows()

            return "break"

    def _toggle_selected_rows(self):

        for row_id in self.tree.selection():

            if row_id in self.selected_keys:

                self.selected_keys.remove(row_id)

            else:

                self.selected_keys.add(row_id)

        self._render_rows()

    def _open_selected_folder(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showinfo("Select Order", "Please select an order from the list first.", parent=self)

            return

        item = self.local_items.get(selected[0])

        if item and item.get("path") and os.path.isdir(item["path"]):

            os.startfile(item["path"])

        else:

            messagebox.showwarning("Not Found", "Folder location not found on disk.", parent=self)

    def _make_selected_online(self):

        if not self.selected_keys:

            messagebox.showinfo("No Selection", "Please check at least one order to make online.", parent=self)

            return

        to_free = [self.local_items[k] for k in self.selected_keys if k in self.local_items]

        total_sz = sum(it.get("size_bytes", 0) for it in to_free)

        confirm = messagebox.askyesno(

            "Free Up Local Storage",

            f"Make {len(to_free)} selected order(s) ({format_bytes(total_sz)}) Online-Only?\n\n"

            "This will instantly reclaim physical hard drive space while preserving all files safely in Dropbox cloud.",

            parent=self

        )

        if not confirm:

            return

        def _worker():

            hist = load_history()

            for it in to_free:

                p = it.get("path")

                oid = it.get("order_id")

                vendor = it.get("vendor")

                if p and os.path.isdir(p):

                    try:

                        free_up_space_cfapi(p)

                        mark_order_history(oid, vendor, p, "online", it.get("files", 0), 0)

                    except Exception:

                        pass

            self.parent.after(0, lambda: [

                self._load_local_orders(),

                self.parent._update_storage_metrics(),

                self.parent._update_leftover_badge(),

                messagebox.showinfo("Completed", f"Successfully freed {format_bytes(total_sz)} across {len(to_free)} orders!", parent=self)

            ])

        threading.Thread(target=_worker, daemon=True).start()

class OrderReviewDialog(tk.Toplevel):

    """

    Inspects queued orders in the Sync List Dashboard, analyzes folder size/files,

    and allows selective downloading/filtering of subfolders (e.g. Raw, Sample, Batch).

    """

    def __init__(self, parent):

        super().__init__(parent)

        self.parent = parent

        self.title("🔍 Order Review & Smart File Filter")

        self.geometry("960x620")

        self.minsize(800, 500)

        self.theme_name = getattr(parent, "theme_name", "light")
        self.theme = getattr(parent, "theme", BRAND_THEMES[self.theme_name])
        self.config_data = getattr(parent, "config_data", {})

        t = self.theme

        self.configure(bg=t["bg_canvas"])

        self.transient(parent)

        self.grab_set()

        try:

            x = parent.winfo_x() + (parent.winfo_width() // 2) - 480

            y = parent.winfo_y() + (parent.winfo_height() // 2) - 310

            self.geometry(f"+{max(x, 50)}+{max(y, 50)}")

        except Exception:

            pass

        self.current_order_id = None

        self.current_folder_path = None

        self.subfolder_vars = {}

        self.subfolder_stats = {}

        self._create_widgets()

        self._load_dashboard_orders()

    def _create_widgets(self):

        t = self.theme

        # 1. Top Header

        top_frame = tk.Frame(self, bg=t["bg_canvas"])

        top_frame.pack(fill="x", padx=16, pady=(12, 6))

        title_lbl = tk.Label(
            top_frame,
            text="🔍 Order Review & Smart File Filter",
            font=("Segoe UI", 13, "bold"),
            bg=t["bg_canvas"],
            fg=t["primary"] if self.theme_name == "light" else t["secondary"]
        )
        title_lbl.pack(side="left")

        sub_lbl = tk.Label(
            top_frame,
            text="Inspect folders and exclude heavy unneeded files (e.g. Raw, Samples) before downloading.",
            font=("Segoe UI", 10),
            bg=t["bg_canvas"],
            fg=t["text_muted"]
        )
        sub_lbl.pack(side="left", padx=10, pady=(3, 0))

        close_btn = tk.Button(
            top_frame,
            text="✕ Close",
            command=self.destroy,
            bg=t.get("btn_close_bg", "#e2e8f0"),
            fg=t.get("btn_close_fg", "#0f172a"),
            activebackground=t["border"],
            activeforeground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=12,
            pady=4
        )
        close_btn.pack(side="right")

        # 2. Main Horizontal Panes (Left: Orders List, Right: Subfolder / File Inspector)

        paned = tk.PanedWindow(self, orient="horizontal", bg=t["bg_canvas"], bd=0, sashwidth=4)

        paned.pack(fill="both", expand=True, padx=16, pady=4)

        # Left Card: Orders in Dashboard

        left_card = tk.Frame(paned, bg=t["bg_card"], bd=1, relief="solid")

        paned.add(left_card, minsize=320, width=380)

        left_header = tk.Frame(left_card, bg=t["bg_card"])

        left_header.pack(fill="x", padx=10, pady=8)

        tk.Label(left_header, text="📋 Dashboard Orders:", font=("Segoe UI", 10, "bold"), bg=t["bg_card"], fg=t["text_main"]).pack(side="left")

        tree_frame = tk.Frame(left_card, bg=t["bg_input"])

        tree_frame.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        cols = ("order_id", "vendor", "files", "size", "filter")

        self.orders_tree = ttk.Treeview(tree_frame, columns=cols, show="headings", selectmode="browse")

        self.orders_tree.heading("order_id", text="Order ID")

        self.orders_tree.heading("vendor", text="Vendor")

        self.orders_tree.heading("files", text="Files")

        self.orders_tree.heading("size", text="Disk Size")

        self.orders_tree.heading("filter", text="Filter")

        self.orders_tree.column("order_id", width=95, anchor="w")

        self.orders_tree.column("vendor", width=105, anchor="w")

        self.orders_tree.column("files", width=55, anchor="center")

        self.orders_tree.column("size", width=80, anchor="center")

        self.orders_tree.column("filter", width=85, anchor="center")

        tree_scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.orders_tree.yview)

        self.orders_tree.configure(yscrollcommand=tree_scroll.set)

        self.orders_tree.pack(side="left", fill="both", expand=True)

        tree_scroll.pack(side="right", fill="y")

        self.orders_tree.bind("<<TreeviewSelect>>", self._on_order_selected)

        # Right Card: Folder Structure & Filter Controls

        right_card = tk.Frame(paned, bg=t["bg_card"], bd=1, relief="solid")

        paned.add(right_card, minsize=420)

        self.right_header_lbl = tk.Label(

            right_card,

            text="📁 Select an order on the left to inspect files",

            font=("Segoe UI", 10, "bold"),

            bg=t["bg_card"],

            fg=t["secondary"]

        )

        self.right_header_lbl.pack(anchor="w", padx=12, pady=(10, 4))

        # Quick Preset Buttons

        preset_bar = tk.Frame(right_card, bg=t["bg_card"])

        preset_bar.pack(fill="x", padx=10, pady=(2, 6))

        tk.Button(

            preset_bar,

            text="🎯 QC Images Only (.tif, .psd, .jpg)",

            command=self._preset_qc_only,

            bg=t["border"],

            fg="white",

            relief="flat",

            font=("Segoe UI", 8),

            cursor="hand2",

            padx=6,

            pady=2

        ).pack(side="left", padx=(0, 4))

        tk.Button(

            preset_bar,

            text="⚡ Exclude RAW / Samples",

            command=self._preset_exclude_raw,

            bg=t["border"],

            fg="white",

            relief="flat",

            font=("Segoe UI", 8),

            cursor="hand2",

            padx=6,

            pady=2

        ).pack(side="left", padx=(0, 4))

        tk.Button(

            preset_bar,

            text="☑ All",

            command=self._preset_all,

            bg=t["border"],

            fg="white",

            relief="flat",

            font=("Segoe UI", 8),

            cursor="hand2",

            padx=6,

            pady=2

        ).pack(side="left")

        # Scrollable Frame for subfolder checkboxes

        sub_canvas_frame = tk.Frame(right_card, bg=t["bg_input"])

        sub_canvas_frame.pack(fill="both", expand=True, padx=10, pady=4)

        self.canvas = tk.Canvas(sub_canvas_frame, bg=t["bg_input"], highlightthickness=0)

        self.canvas_scroll = ttk.Scrollbar(sub_canvas_frame, orient="vertical", command=self.canvas.yview)

        self.canvas.configure(yscrollcommand=self.canvas_scroll.set)

        self.checkbox_container = tk.Frame(self.canvas, bg=t["bg_input"])

        self.canvas_window = self.canvas.create_window((0, 0), window=self.checkbox_container, anchor="nw")

        self.checkbox_container.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(self.canvas_window, width=e.width))

        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas_scroll.pack(side="right", fill="y")

        # Bottom Filter Summary & Save Bar

        bottom_bar = tk.Frame(right_card, bg=t["bg_card"])

        bottom_bar.pack(fill="x", padx=10, pady=(6, 10))

        self.filter_summary_lbl = tk.Label(

            bottom_bar,

            text="Selected: 0 files (0 B) of 0 files (0 B)",

            font=("Segoe UI", 9, "bold"),

            bg=t["bg_card"],

            fg=t["success"]

        )

        self.filter_summary_lbl.pack(side="left")

        self.btn_save_filter = tk.Button(

            bottom_bar,

            text="💾 Save Filter for this Order",

            command=self._save_filter,

            state="disabled",

            bg=t["success"],

            fg="white",

            activebackground=t["success_hover"],

            activeforeground="white",

            relief="flat",

            font=("Segoe UI", 9, "bold"),

            cursor="hand2",

            padx=12,

            pady=4

        )

        self.btn_save_filter.pack(side="right")

    def _load_dashboard_orders(self):

        self.orders_tree.delete(*self.orders_tree.get_children())

        for key, info in self.parent.resolved_orders.items():

            if not isinstance(info, dict) or not info.get("path"):

                continue

            oid = str(info.get("order_id", "")).strip()

            vendor = str(info.get("vendor", "")).strip()

            files = str(info.get("files", 0))

            sz = info.get("size_bytes", 0)

            clean_id = normalize_order_id(oid)

            f_status = "Custom" if clean_id in self.parent.order_file_whitelists else "All Files"

            vals = (f"#{clean_id}", vendor, files, format_bytes(sz), f_status)

            if not self.orders_tree.exists(key):

                self.orders_tree.insert("", "end", iid=key, values=vals)

    def _on_order_selected(self, event):

        sel = self.orders_tree.selection()

        if not sel:

            return

        key = sel[0]

        info = self.parent.resolved_orders.get(key)

        if not info or not info.get("path") or not os.path.isdir(info["path"]):

            return

        self.current_order_id = normalize_order_id(str(info.get("order_id", "")))

        self.current_folder_path = info["path"]

        vendor = info.get("vendor", "")

        self.right_header_lbl.config(

            text=f"📁 Inspecting: #{self.current_order_id} ({vendor}) — {os.path.basename(self.current_folder_path)}"

        )

        self._analyze_folder(self.current_folder_path)

    def _analyze_folder(self, folder_path):

        for widget in self.checkbox_container.winfo_children():

            widget.destroy()

        self.subfolder_vars.clear()

        self.subfolder_stats.clear()

        existing_whitelist = self.parent.order_file_whitelists.get(self.current_order_id)

        groups = {}

        for root_dir, _, files in os.walk(folder_path):

            rel_dir = os.path.relpath(root_dir, folder_path)

            parts = rel_dir.split(os.sep) if rel_dir != "." else []

            group_name = parts[0] if parts else "[Direct Folder Files]"

            if group_name not in groups:

                groups[group_name] = {"files": 0, "bytes": 0, "file_list": []}

            for f in files:

                if f.lower() in {"desktop.ini", ".dropbox", ".dropbox.attr", "thumbs.db"}:

                    continue

                fp = os.path.join(root_dir, f)

                try:

                    f_sz = os.path.getsize(fp)

                except Exception:

                    f_sz = 0

                groups[group_name]["files"] += 1

                groups[group_name]["bytes"] += f_sz

                groups[group_name]["file_list"].append(fp)

        self.subfolder_stats = groups

        for g_name, data in groups.items():

            cnt = data["files"]

            b_sz = data["bytes"]

            init_val = True

            if existing_whitelist is not None:

                group_fps = set(data["file_list"])

                init_val = bool(group_fps.intersection(existing_whitelist))

            var = tk.BooleanVar(value=init_val)

            self.subfolder_vars[g_name] = var

            cb_frame = tk.Frame(self.checkbox_container, bg=t["bg_input"])

            cb_frame.pack(fill="x", padx=10, pady=3)

            cb = tk.Checkbutton(

                cb_frame,

                text=f"📁  {g_name}  ({cnt} files, {format_bytes(b_sz)})",

                variable=var,

                command=self._recalculate_selected_size,

                bg=t["bg_input"],

                fg=t["text_main"],

                activebackground="#181825",

                activeforeground=t["secondary"],

                selectcolor="#252538",

                font=("Segoe UI", 9)

            )

            cb.pack(side="left")

        self.btn_save_filter.config(state="normal")

        self._recalculate_selected_size()

    def _recalculate_selected_size(self):

        tot_files = 0

        tot_bytes = 0

        sel_files = 0

        sel_bytes = 0

        for g_name, data in self.subfolder_stats.items():

            tot_files += data["files"]

            tot_bytes += data["bytes"]

            var = self.subfolder_vars.get(g_name)

            if var and var.get():

                sel_files += data["files"]

                sel_bytes += data["bytes"]

        self.filter_summary_lbl.config(

            text=f"Selected: {sel_files} files ({format_bytes(sel_bytes)}) / Total {tot_files} files ({format_bytes(tot_bytes)})"

        )

    def _preset_qc_only(self):

        allowed_exts = {".tif", ".tiff", ".psd", ".jpg", ".jpeg", ".png"}

        for g_name, data in self.subfolder_stats.items():

            has_qc = any(os.path.splitext(fp)[1].lower() in allowed_exts for fp in data["file_list"])

            var = self.subfolder_vars.get(g_name)

            if var:

                var.set(has_qc)

        self._recalculate_selected_size()

    def _preset_exclude_raw(self):

        for g_name, data in self.subfolder_stats.items():

            is_raw = any(k in g_name.lower() for k in ["raw", "sample", "reference", "source"])

            var = self.subfolder_vars.get(g_name)

            if var:

                var.set(not is_raw)

        self._recalculate_selected_size()

    def _preset_all(self):

        for var in self.subfolder_vars.values():

            var.set(True)

        self._recalculate_selected_size()

    def _save_filter(self):

        if not self.current_order_id:

            return

        allowed_fps = set()

        for g_name, data in self.subfolder_stats.items():

            var = self.subfolder_vars.get(g_name)

            if var and var.get():

                allowed_fps.update(data["file_list"])

        self.parent.order_file_whitelists[self.current_order_id] = allowed_fps

        self._load_dashboard_orders()

        self.parent.status_var.set(f"Filter saved for #{self.current_order_id}: {len(allowed_fps)} files will be synced.")

        messagebox.showinfo(

            "Filter Applied",

            f"Successfully applied custom filter to #{self.current_order_id}!\nOnly {len(allowed_fps)} selected file(s) will be downloaded.",

            parent=self

        )

class HistoryTrackerDialog(tk.Toplevel):

    def __init__(self, parent):

        super().__init__(parent)

        self.parent = parent

        self.title("Pending Orders & History Tracker")

        self.geometry("960x600")

        self.minsize(800, 480)

        self.theme_name = getattr(parent, "theme_name", "light")
        self.theme = getattr(parent, "theme", BRAND_THEMES[self.theme_name])
        self.config_data = getattr(parent, "config_data", {})

        t = self.theme

        self.configure(bg=t["bg_canvas"])

        # History icon from Icon/ folder for window & header
        self._history_win_icon = None
        self._history_hdr_icon = None
        try:
            icon_dir = get_icon_dir()
            for fname in ("Hisistory.png", "History.png"):
                fpath = os.path.join(icon_dir, fname)
                if os.path.isfile(fpath):
                    resample = Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS
                    im = Image.open(fpath).convert("RGBA")
                    self._history_win_icon = ImageTk.PhotoImage(im.resize((32, 32), resample))
                    self._history_hdr_icon = ImageTk.PhotoImage(im.resize((18, 18), resample))
                    self.iconphoto(False, self._history_win_icon)
                    break
        except Exception:
            pass

        self.transient(parent)

        self.grab_set()

        try:

            x = parent.winfo_x() + (parent.winfo_width() // 2) - 480

            y = parent.winfo_y() + (parent.winfo_height() // 2) - 300

            self.geometry(f"+{max(x, 50)}+{max(y, 50)}")

        except Exception:

            pass

        self.filter_var = tk.StringVar(value="pending")

        self.search_var = tk.StringVar(value="")

        self._create_widgets()

        self._refresh_data()

    def _create_widgets(self):

        t = self.theme

        # 1. Top Header Frame

        top_frame = tk.Frame(self, bg=t["bg_canvas"])

        top_frame.pack(fill="x", padx=16, pady=(12, 6))

        title_lbl = tk.Label(
            top_frame,
            text=" Pending Orders & History Tracker" if self._history_hdr_icon else "Pending Orders & History Tracker",
            image=self._history_hdr_icon if self._history_hdr_icon else "",
            compound="left",
            font=("Segoe UI", 13, "bold"),
            bg=t["bg_canvas"],
            fg=t["primary"] if self.theme_name == "light" else t["secondary"]
        )
        title_lbl.pack(side="left")

        subtitle_lbl = tk.Label(
            top_frame,
            text="Track downloaded orders, search records, and free up hard disk space.",
            font=("Segoe UI", 10),
            bg=t["bg_canvas"],
            fg=t["text_muted"]
        )
        subtitle_lbl.pack(side="left", padx=10, pady=(3, 0))

        close_btn = tk.Button(
            top_frame,
            text="✕ Close",
            command=self.destroy,
            bg=t.get("btn_close_bg", "#e2e8f0"),
            fg=t.get("btn_close_fg", "#0f172a"),
            activebackground=t["border"],
            activeforeground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=12,
            pady=4
        )
        close_btn.pack(side="right")

        # 2. Control Bar (Filter, Search & Stats)
        ctrl_card = tk.Frame(self, bg=t["bg_card"], bd=1, relief="solid")
        ctrl_card.pack(fill="x", padx=16, pady=4)

        # Filter Radios on Left
        filter_box = tk.Frame(ctrl_card, bg=t["bg_card"])
        filter_box.pack(side="left", padx=10, pady=6)

        tk.Label(filter_box, text="Filter:", bg=t["bg_card"], fg=t["text_main"], font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 6))

        rb_pending = tk.Radiobutton(
            filter_box,
            text="🔴 Pending Local Only",
            variable=self.filter_var,
            value="pending",
            command=self._refresh_data,
            bg=t["bg_card"],
            fg=t["text_main"],
            activebackground=t["bg_card"],
            activeforeground=t["primary"],
            selectcolor=t["bg_card"],
            font=("Segoe UI", 10, "bold")
        )
        rb_pending.pack(side="left", padx=4)

        rb_all = tk.Radiobutton(
            filter_box,
            text="📋 All History",
            variable=self.filter_var,
            value="all",
            command=self._refresh_data,
            bg=t["bg_card"],
            fg=t["text_muted"],
            activebackground=t["bg_card"],
            activeforeground=t["primary"],
            selectcolor=t["bg_card"],
            font=("Segoe UI", 10)
        )
        rb_all.pack(side="left", padx=4)

        # Search Bar in Middle
        search_box = tk.Frame(ctrl_card, bg=t["bg_card"])
        search_box.pack(side="left", padx=14, pady=6)

        tk.Label(search_box, text="🔍 Search:", bg=t["bg_card"], fg=t["text_muted"], font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 4))

        self.search_entry = tk.Entry(
            search_box,
            textvariable=self.search_var,
            bg=t["bg_input"],
            fg=t["text_main"],
            insertbackground=t["text_main"],
            relief="flat",
            font=("Segoe UI", 10),
            width=20
        )
        self.search_entry.pack(side="left", ipady=2)
        self.search_entry.bind("<KeyRelease>", lambda e: self._refresh_data())

        search_clear_btn = tk.Button(
            search_box,
            text="✕",
            command=self._clear_search,
            bg=t.get("btn_close_bg", "#e2e8f0"),
            fg=t.get("btn_close_fg", "#0f172a"),
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=6,
            pady=2
        )
        search_clear_btn.pack(side="left", padx=(2, 0))

        # Stats Label on Right
        self.stats_lbl = tk.Label(
            ctrl_card,
            text="Pending: 0 | Online: 0 | Total: 0",
            bg=t["bg_card"],
            fg=t["primary"] if self.theme_name == "light" else t["secondary"],
            font=("Segoe UI", 10, "bold")
        )
        self.stats_lbl.pack(side="right", padx=12, pady=6)

        # 3. Table (Treeview)
        tree_frame = tk.Frame(self, bg=t["bg_input"])
        tree_frame.pack(fill="both", expand=True, padx=16, pady=4)

        columns = ("order_id", "vendor", "status", "files", "size", "time")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="extended")
        self.tree.heading("order_id", text="Order ID")
        self.tree.heading("vendor", text="Vendor")
        self.tree.heading("status", text="Sync Status")
        self.tree.heading("files", text="Files")
        self.tree.heading("size", text="Disk Size")
        self.tree.heading("time", text="Downloaded / Updated")

        self.tree.column("order_id", width=110, anchor="w")
        self.tree.column("vendor", width=130, anchor="w")
        self.tree.column("status", width=160, anchor="center")
        self.tree.column("files", width=60, anchor="center")
        self.tree.column("size", width=95, anchor="center")
        self.tree.column("time", width=170, anchor="center")

        tree_scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll.set)
        self.tree.pack(side="left", fill="both", expand=True)
        tree_scroll.pack(side="right", fill="y")

        self.tree.tag_configure("pending_tag", foreground=t["danger"])
        self.tree.tag_configure("online_tag", foreground=t["success"])
        self.tree.bind("<Double-1>", lambda e: self._open_selected_folder())

        # Context Menu
        self.context_menu = tk.Menu(self, tearoff=0, bg=t["bg_card"], fg=t["text_main"], activebackground=t["primary"], activeforeground="white")

        self.context_menu.add_command(label="📂 Open in File Explorer", command=self._open_selected_folder)

        self.context_menu.add_command(label="☁ Make this Order Online-Only", command=self._free_selected)

        self.context_menu.add_command(label="📋 Load into Main QC Table", command=self._load_to_main_table)

        self.tree.bind("<Button-3>", self._on_tree_right_click)

        # 4. Action Buttons Bar at Bottom

        btn_bar = tk.Frame(self, bg=t["bg_canvas"])

        btn_bar.pack(fill="x", padx=16, pady=(6, 12))

        # Left Action Group

        left_btns = tk.Frame(btn_bar, bg=t["bg_canvas"])

        left_btns.pack(side="left")

        open_btn = tk.Button(

            left_btns,

            text="📂 Open Folder",

            command=self._open_selected_folder,

            bg=t["border"],

            fg="white",

            relief="flat",

            font=("Segoe UI", 9),

            cursor="hand2",

            padx=10,

            pady=4

        )

        open_btn.pack(side="left", padx=(0, 6))

        load_btn = tk.Button(

            left_btns,

            text="📋 Load to QC Table",

            command=self._load_to_main_table,

            bg=t["border"],

            fg="white",

            relief="flat",

            font=("Segoe UI", 9),

            cursor="hand2",

            padx=10,

            pady=4

        )

        load_btn.pack(side="left", padx=(0, 6))

        clear_hist_btn = tk.Button(

            left_btns,

            text="🗑️ Clear Completed History",

            command=self._clear_online_history,

            bg=t["bg_card"],

            fg=t["text_muted"],

            activebackground="#ef4444",

            activeforeground="white",

            relief="flat",

            font=("Segoe UI", 8),

            cursor="hand2",

            padx=8,

            pady=4

        )

        clear_hist_btn.pack(side="left")

        clean_all_hist_btn = tk.Button(

            left_btns,

            text="🗑️ Clean All History",

            command=self._clean_all_history,

            bg="#7f1d1d",

            fg="#fca5a5",

            activebackground="#ef4444",

            activeforeground="white",

            relief="flat",

            font=("Segoe UI", 8, "bold"),

            cursor="hand2",

            padx=8,

            pady=4

        )

        clean_all_hist_btn.pack(side="left", padx=(6, 0))

        # Right Action Group (Primary Cleanup Actions)

        right_btns = tk.Frame(btn_bar, bg=t["bg_canvas"])

        right_btns.pack(side="right")

        single_online_btn = tk.Button(

            right_btns,

            text="☁ Make Selected Online",

            command=self._free_selected,

            bg="#0284c7",

            fg="white",

            activebackground="#0369a1",

            activeforeground="white",

            relief="flat",

            font=("Segoe UI", 9, "bold"),

            cursor="hand2",

            padx=12,

            pady=5

        )

        single_online_btn.pack(side="left", padx=(0, 6))

        free_all_btn = tk.Button(

            right_btns,

            text="⚡ Make ALL Pending Online (Free Space)",

            command=self._free_all_pending,

            bg=t["success"],

            fg="white",

            activebackground=t["success_hover"],

            activeforeground="white",

            relief="flat",

            font=("Segoe UI", 9, "bold"),

            cursor="hand2",

            padx=14,

            pady=5

        )

        free_all_btn.pack(side="left")

    def _clear_search(self):

        self.search_var.set("")

        self._refresh_data()

    def _on_tree_right_click(self, event):

        row_id = self.tree.identify_row(event.y)

        if row_id:

            self.tree.selection_set(row_id)

            self.context_menu.post(event.x_root, event.y_root)

    def _refresh_data(self):

        self.tree.delete(*self.tree.get_children())

        hist = load_history()

        filter_mode = self.filter_var.get()

        query = self.search_var.get().strip().lower()

        local_count = 0

        online_count = 0

        total_local_bytes = 0

        # Count and sync with existing paths

        updated = False

        for key, item in list(hist.items()):

            p = item.get("path")

            if item.get("status") == "local":

                if not p or not os.path.isdir(p):

                    item["status"] = "online"

                    item["size_bytes"] = 0

                    hist[key] = item

                    updated = True

            if item.get("status") == "local":

                local_count += 1

                b = item.get("size_bytes", 0)

                if not b and p and os.path.isdir(p):

                    b = get_folder_size_bytes(p)

                    item["size_bytes"] = b

                    updated = True

                total_local_bytes += b or 0

            else:

                online_count += 1

        if updated:

            save_history(hist)

        self.stats_lbl.config(

            text=f"🔴 Pending Local: {local_count} | 🟢 Online: {online_count} | 📁 Total: {len(hist)} | 📦 Local Size: {format_bytes(total_local_bytes)}"

        )

        sorted_keys = sorted(

            hist.keys(),

            key=lambda k: (

                0 if hist[k].get("status") == "local" else 1,

                hist[k].get("last_updated") or hist[k].get("downloaded_at") or ""

            ),

            reverse=False

        )

        for key in sorted_keys:

            entry = hist[key]

            status = entry.get("status", "online")

            order_id = str(entry.get("order_id", key))

            vendor = str(entry.get("vendor", "-"))

            if filter_mode == "pending" and status != "local":

                continue

            if query:

                if query not in order_id.lower() and query not in vendor.lower() and query not in status.lower():

                    continue

            status_display = "🔴 Local (Disk Active)" if status == "local" else "🟢 Online (0 Bytes)"

            tag = "pending_tag" if status == "local" else "online_tag"

            time_display = entry.get("downloaded_at") or entry.get("last_updated") or "-"

            files_display = str(entry.get("files", 0))

            size_display = format_bytes(entry.get("size_bytes", 0)) if status == "local" else "0 B (Cloud)"

            self.tree.insert(

                "",

                "end",

                iid=key,

                values=(

                    f"#{order_id}",

                    vendor,

                    status_display,

                    files_display,

                    size_display,

                    time_display

                ),

                tags=(tag,)

            )

    def _open_selected_folder(self):

        selected = self.tree.selection()

        if not selected:

            return

        item_key = selected[0]

        hist = load_history()

        entry = hist.get(item_key)

        if entry and entry.get("path") and os.path.isdir(entry["path"]):

            try:

                os.startfile(entry["path"])

            except Exception as e:

                messagebox.showerror("Error", f"Failed to open folder:\n{e}", parent=self)

        else:

            messagebox.showwarning("Folder Missing", "Folder path was not found on this computer.", parent=self)

    def _free_selected(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showinfo("Select Order", "Please select at least one order from the list.", parent=self)

            return

        hist = load_history()

        count = 0

        for item_key in selected:

            entry = hist.get(item_key)

            if not entry:

                continue

            p = entry.get("path")

            if p and os.path.isdir(p):

                try:

                    free_up_space_cfapi(p)

                except Exception:

                    pass

            mark_order_history(entry["order_id"], entry.get("vendor"), p, "online", entry.get("files", 0), 0)

            count += 1

        self._refresh_data()

        self.parent._update_leftover_badge()

        self.parent._update_storage_metrics()

        messagebox.showinfo("Online Complete", f"Successfully converted {count} order(s) to Online-Only!", parent=self)

    def _free_all_pending(self):

        tracked = get_tracked_local_orders()

        if not tracked:

            messagebox.showinfo("Clean Drive", "🎉 Excellent! No pending local orders found. Your disk space is clean.", parent=self)

            return

        confirm = messagebox.askyesno(

            "Make All Pending Online",

            f"You have {len(tracked)} pending local order(s) taking disk space.\n\n"

            f"Do you want to convert these {len(tracked)} order(s) to Online-Only to free up hard drive space?\n\n"

            "(No other Dropbox folders will be affected.)",

            parent=self

        )

        if not confirm:

            return

        self.parent._free_orders_in_background(tracked)

        self._refresh_data()

        self.parent._update_leftover_badge()

        self.parent._update_storage_metrics()

        messagebox.showinfo(

            "Space Freed",

            f"Successfully converted {len(tracked)} pending order(s) to Online-Only!\nHard drive space has been recovered.",

            parent=self

        )

    def _load_to_main_table(self):

        selected = self.tree.selection()

        hist = load_history()

        orders_to_load = []

        if selected:

            for s in selected:

                if s in hist:

                    orders_to_load.append(hist[s])

        else:

            for iid in self.tree.get_children():

                if iid in hist:

                    orders_to_load.append(hist[iid])

        if not orders_to_load:

            messagebox.showinfo("Info", "No orders available to load.", parent=self)

            return

        unique_ids = list(dict.fromkeys([it["order_id"] for it in orders_to_load]))

        formatted = "\n".join([f"#{oid}" for oid in unique_ids])

        self.parent.input_text.delete("1.0", "end")

        self.parent.input_text.insert("1.0", formatted)

        self.parent._update_order_count()

        self.parent.status_var.set(f"Loaded {len(unique_ids)} order(s) from history into QC input.")

        messagebox.showinfo("Success", f"Loaded {len(unique_ids)} order ID(s) into the main QC window!", parent=self)

        self.destroy()

    def _clear_online_history(self):

        hist = load_history()

        cleaned_hist = {k: v for k, v in hist.items() if v.get("status") == "local"}

        cleared_count = len(hist) - len(cleaned_hist)

        if cleared_count == 0:

            messagebox.showinfo("History Clean", "No completed online records to clear.", parent=self)

            return

        confirm = messagebox.askyesno(

            "Clear Completed History",

            f"Clear {cleared_count} completed (Online) order record(s) from history?\n\n"

            "(Pending local orders will be kept safely.)",

            parent=self

        )

        if confirm:

            save_history(cleaned_hist)

            self._refresh_data()

            self.parent._update_leftover_badge()

            messagebox.showinfo("Completed", f"Cleared {cleared_count} completed record(s) from history.", parent=self)

    def _clean_all_history(self):

        hist = load_history()

        if not hist:

            messagebox.showinfo("History Clean", "History is already empty.", parent=self)

            return

        confirm = messagebox.askyesno(

            "Clean All History",

            f"⚠️ WARNING: This will permanently delete ALL {len(hist)} order record(s) from history (both pending local and online).\n\n"

            "Are you sure you want to proceed?",

            icon="warning",

            parent=self

        )

        if confirm:

            save_history({})

            self._refresh_data()

            self.parent._update_leftover_badge()

            self.parent._update_storage_metrics()

            messagebox.showinfo("Completed", "All order history has been deleted.", parent=self)

def fetch_all_releases():

    releases = []

    

    # 1. Inspect local versions folder for verified cached builds

    local_versions = {}

    v_dir = os.path.join(APP_DIR, "versions")

    if os.path.exists(v_dir):

        for fname in os.listdir(v_dir):

            if fname.lower().endswith(".exe") and "qc_batch_loader" in fname.lower():

                m = re.search(r"v\d+\.\d+(?:\.\d+)?", fname, re.IGNORECASE)

                if m:

                    tag = m.group(0).lower()

                    local_versions[tag] = os.path.join(v_dir, fname)

    # 2. Query GitHub Releases for published executables

    github_releases = {}

    try:

        url = f"https://api.github.com/repos/{GITHUB_REPO}/releases"

        req = urllib.request.Request(url, headers={"User-Agent": "QC-Batch-Loader"})

        with urllib.request.urlopen(req, timeout=5) as resp:

            data = json.loads(resp.read().decode("utf-8"))

            for r in data:

                tag = r.get("tag_name", "").strip()

                exe_url = None

                for a in r.get("assets", []):

                    if a.get("name", "").lower().endswith(".exe"):

                        exe_url = a.get("browser_download_url")

                        break

                if exe_url:

                    github_releases[tag] = {

                        "tag": tag,

                        "name": r.get("name") or tag,

                        "date": (r.get("published_at") or "")[:10],

                        "body": r.get("body") or "",

                        "download_url": exe_url,

                        "html_url": r.get("html_url") or f"https://github.com/{GITHUB_REPO}/releases/tag/{tag}",

                        "source": "github"

                    }

    except Exception as e:

        print("GitHub releases query note:", e)

    # 3. Read CHANGELOG for metadata & notes

    changelog_meta = {}

    cl_path = os.path.join(APP_DIR, "CHANGELOG.md")

    if os.path.exists(cl_path):

        try:

            with open(cl_path, "r", encoding="utf-8") as f:

                content = f.read()

            pattern = r"## \[([^\]]+)\](?:\s*-\s*([^\n]+))?\n(.*?)(?=\n## \[|\Z)"

            for tag, date_str, body in re.findall(pattern, content, re.DOTALL):

                tag = tag.strip()

                changelog_meta[tag] = {

                    "date": date_str.strip() if date_str else "",

                    "body": body.strip()

                }

        except Exception:

            pass

    # Only include VERIFIED AVAILABLE releases (active build, local binary, or valid GitHub asset)

    candidate_tags = [CURRENT_VERSION, "v2.0.10", "v2.0.9", "v2.0.8", "v2.0.7", "v2.0.6", "v2.0.5", "v2.0.4", "v2.0.3", "v2.0.2", "v2.0.1", "v2.0.0", "v1.2.3", "v1.9.13", "v1.9.12", "v1.9.11", "v1.9.10", "v1.9.9", "v1.9.8", "v1.9.7", "v1.9.6", "v1.9.5", "v1.9.4", "v1.9.3", "v1.9.2", "v1.9.1", "v1.9.0", "v1.8.0", "v1.7.0", "v1.6.0", "v1.5.0", "v1.4.0", "v1.3.0", "v1.2.0"]

    for t in github_releases:

        if t not in candidate_tags:

            candidate_tags.append(t)

    for t in local_versions:

        if t not in candidate_tags:

            candidate_tags.append(t)

    for tag in candidate_tags:

        has_local = tag in local_versions and os.path.exists(local_versions[tag])

        has_github = tag in github_releases and github_releases[tag].get("download_url")

        is_current = (tag == CURRENT_VERSION)

        # Exclude phantom / unavailable versions

        if not (has_local or has_github or is_current):

            continue

        meta = changelog_meta.get(tag, {})

        gh_item = github_releases.get(tag, {})

        date = gh_item.get("date") or meta.get("date") or "2026-11-04"

        body = gh_item.get("body") or meta.get("body") or "Verified stable release build."

        download_url = gh_item.get("download_url")

        if not download_url:

            download_url = f"https://github.com/{GITHUB_REPO}/releases/download/{tag}/Path_OrderSync_Pro.exe"

        releases.append({

            "tag": tag,

            "name": gh_item.get("name") or f"Release {tag}",

            "date": date,

            "body": body,

            "download_url": download_url,

            "local_path": local_versions.get(tag),

            "html_url": gh_item.get("html_url") or f"https://github.com/{GITHUB_REPO}/releases/tag/{tag}",

            "is_available": True

        })

    return releases

class SettingsDialog(ctk.CTkToplevel):
    """
    Settings Center:
    1. Dropbox Root (Automatic save, Browse only, clean heading)
    2. Theme Mode (Light / Dark - Real-time smooth toggle without hanging or freezing)
    3. Version & Updates (Shows active version, update alerts)
    """
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title("Settings")
        self.geometry("640x500")
        self.minsize(580, 440)
        self.theme = getattr(parent, "theme", BRAND_THEMES["light"])
        t = self.theme
        self.configure(fg_color=t["bg_canvas"])
        # Allow Settings dialog to go behind other Windows applications when user switches windows
        self.transient(parent)
        self.attributes("-topmost", False)
        self.lift()
        self.deiconify()
        self.after(120, self._bring_to_front)
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.bind("<Destroy>", self._on_destroy_event)

        # Track active dialog on parent to prevent multiple instances or event locks
        parent.settings_dialog = self
        self._section_labels = []
        self.vendor_expanded = False

        # Settings Icon from Icon/Settings.png for Settings window
        self._settings_win_icon = None
        try:
            s_ico_path = os.path.join(get_icon_dir(), "Settings.png")
            if os.path.isfile(s_ico_path):
                resample = Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS
                im = Image.open(s_ico_path).convert("RGBA").resize((32, 32), resample)
                self._settings_win_icon = ImageTk.PhotoImage(im)
                self.iconphoto(False, self._settings_win_icon)
                self.after(250, lambda: self.iconphoto(False, self._settings_win_icon) if self.winfo_exists() else None)
        except Exception:
            pass

        try:
            x = parent.winfo_x() + (parent.winfo_width() // 2) - 320
            y = parent.winfo_y() + (parent.winfo_height() // 2) - 250
            self.geometry(f"+{max(x, 40)}+{max(y, 40)}")
        except Exception:
            pass

        self._create_widgets()
        self._bind_mousewheel_recursive(self)
        try:
            self.focus_force()
        except Exception:
            pass

    def _on_mousewheel(self, event):
        if not hasattr(self, "scroll_body") or not self.scroll_body.winfo_exists():
            return
        canvas = getattr(self.scroll_body, "_parent_canvas", None)
        if not canvas or not canvas.winfo_exists():
            return
        if getattr(event, "num", None) == 4:
            canvas.yview_scroll(-35, "units")
            return "break"
        elif getattr(event, "num", None) == 5:
            canvas.yview_scroll(35, "units")
            return "break"
        elif getattr(event, "delta", 0):
            amount = -int(event.delta / 120) * 35
            canvas.yview_scroll(amount, "units")
            return "break"

    def _bind_mousewheel_recursive(self, widget):
        if not widget or not hasattr(widget, "bind"):
            return
        try:
            widget.bind("<MouseWheel>", self._on_mousewheel, add=True)
            widget.bind("<Button-4>", self._on_mousewheel, add=True)
            widget.bind("<Button-5>", self._on_mousewheel, add=True)
        except Exception:
            pass
        for attr in ("_canvas", "_label", "_entry", "_parent_canvas", "_textbox"):
            inner = getattr(widget, attr, None)
            if inner and hasattr(inner, "bind"):
                try:
                    inner.bind("<MouseWheel>", self._on_mousewheel, add=True)
                    inner.bind("<Button-4>", self._on_mousewheel, add=True)
                    inner.bind("<Button-5>", self._on_mousewheel, add=True)
                except Exception:
                    pass
        try:
            for child in widget.winfo_children():
                self._bind_mousewheel_recursive(child)
        except Exception:
            pass

    def _toggle_vendor_section(self, event=None):
        self.vendor_expanded = not getattr(self, "vendor_expanded", False)
        if self.vendor_expanded:
            if hasattr(self, "vnd_collapsible") and self.vnd_collapsible.winfo_exists():
                self.vnd_collapsible.pack(fill="x", pady=(6, 0))
            if hasattr(self, "vnd_toggle_btn") and self.vnd_toggle_btn.winfo_exists():
                self.vnd_toggle_btn.configure(text="▼")
        else:
            if hasattr(self, "vnd_collapsible") and self.vnd_collapsible.winfo_exists():
                self.vnd_collapsible.pack_forget()
            if hasattr(self, "vnd_toggle_btn") and self.vnd_toggle_btn.winfo_exists():
                self.vnd_toggle_btn.configure(text="▶")
        if hasattr(self, "card_vendor") and self.card_vendor.winfo_exists():
            self._bind_mousewheel_recursive(self.card_vendor)
        self.update_idletasks()
        if hasattr(self, "scroll_body") and hasattr(self.scroll_body, "_parent_canvas"):
            self.scroll_body._parent_canvas.configure(scrollregion=self.scroll_body._parent_canvas.bbox("all"))

    def _create_widgets(self):
        t = self.theme
        is_light = (getattr(self.parent, "theme_name", "light") == "light")

        # Main scrollable body
        self.scroll_body = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll_body.pack(fill="both", expand=True, padx=16, pady=16)

        # ==============================================================
        # CARD 1: Dropbox Root (Heading: "Dropbox Root", auto-save, Browse only)
        # ==============================================================
        self.card_path = ctk.CTkFrame(self.scroll_body, fg_color=t["bg_card"], corner_radius=12, border_width=1, border_color=t["border"])
        self.card_path.pack(fill="x", pady=(0, 14))

        p_inner = ctk.CTkFrame(self.card_path, fg_color="transparent")
        p_inner.pack(fill="x", padx=16, pady=14)

        lbl_p = ctk.CTkLabel(p_inner, text="Dropbox Root", font=("Segoe UI", 12, "bold"), text_color=t["text_main"])
        lbl_p.pack(anchor="w", pady=(0, 8))
        self._section_labels.append(lbl_p)

        row_p = ctk.CTkFrame(p_inner, fg_color="transparent")
        row_p.pack(fill="x")

        cur_path = self.parent.path_var.get() if hasattr(self.parent, "path_var") else ""
        self.path_entry_var = tk.StringVar(value=cur_path)
        self.path_entry = ctk.CTkEntry(
            row_p,
            textvariable=self.path_entry_var,
            fg_color=t["bg_input"],
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            font=("Segoe UI", 11)
        )
        self.path_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.path_entry.bind("<FocusOut>", self._on_path_entry_focusout)

        self.browse_btn = ctk.CTkButton(
            row_p,
            text="Browse...",
            command=self._browse_path,
            fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=84,
            height=30,
            font=("Segoe UI", 10.5)
        )
        self.browse_btn.pack(side="left", padx=(0, 6))

        self.open_dropbox_btn = ctk.CTkButton(
            row_p,
            text="📂 Open Dropbox",
            command=self._open_dropbox_folder,
            fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=124,
            height=30,
            font=("Segoe UI", 10.5)
        )
        self.open_dropbox_btn.pack(side="left")

        # ==============================================================
        # CARD 1.5: FTP / Synology NAS Storage (Heading: "FTP / Synology NAS Path", auto-save)
        # ==============================================================
        self.card_ftp = ctk.CTkFrame(self.scroll_body, fg_color=t["bg_card"], corner_radius=12, border_width=1, border_color=t["border"])
        self.card_ftp.pack(fill="x", pady=(0, 14))

        ftp_inner = ctk.CTkFrame(self.card_ftp, fg_color="transparent")
        ftp_inner.pack(fill="x", padx=16, pady=14)

        lbl_ftp = ctk.CTkLabel(ftp_inner, text="🌐 FTP / Synology NAS Path", font=("Segoe UI", 12, "bold"), text_color=t["text_main"])
        lbl_ftp.pack(anchor="w", pady=(0, 8))
        self._section_labels.append(lbl_ftp)

        row_ftp = ctk.CTkFrame(ftp_inner, fg_color="transparent")
        row_ftp.pack(fill="x")

        cur_ftp = getattr(self.parent, "ftp_path", DEFAULT_FTP_PATH)
        presets = list(FTP_PATH_PRESETS)
        if cur_ftp and cur_ftp not in presets:
            presets.insert(0, cur_ftp)
        self.ftp_entry_var = tk.StringVar(value=cur_ftp if cur_ftp else DEFAULT_FTP_PATH)
        self.ftp_entry = ctk.CTkComboBox(
            row_ftp,
            values=presets,
            variable=self.ftp_entry_var,
            command=self._on_ftp_combo_selected,
            fg_color=t["bg_input"],
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            button_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            button_hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            dropdown_fg_color=t["bg_card"],
            dropdown_text_color=t["text_main"],
            dropdown_hover_color=t.get("tree_select", "#dbeafe" if is_light else "#222d52"),
            corner_radius=8,
            font=("Segoe UI", 11),
            dropdown_font=("Segoe UI", 10.5),
            height=30
        )
        self.ftp_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        if hasattr(self.ftp_entry, "_entry"):
            self.ftp_entry._entry.bind("<FocusOut>", self._on_ftp_entry_focusout)

        self.ftp_browse_btn = ctk.CTkButton(
            row_ftp,
            text="Browse...",
            command=self._browse_ftp_path,
            fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=84,
            height=30,
            font=("Segoe UI", 10.5)
        )
        self.ftp_browse_btn.pack(side="left", padx=(0, 6))

        self.open_ftp_btn = ctk.CTkButton(
            row_ftp,
            text="📂 Open FTP/NAS",
            command=self._open_ftp_folder,
            fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=124,
            height=30,
            font=("Segoe UI", 10.5)
        )
        self.open_ftp_btn.pack(side="left")

        # ==============================================================
        # CARD 2: Theme Mode (Clean heading, no extra icons)
        # ==============================================================
        self.card_theme = ctk.CTkFrame(self.scroll_body, fg_color=t["bg_card"], corner_radius=12, border_width=1, border_color=t["border"])
        self.card_theme.pack(fill="x", pady=(0, 14))

        t_inner = ctk.CTkFrame(self.card_theme, fg_color="transparent")
        t_inner.pack(fill="x", padx=16, pady=14)

        lbl_t = ctk.CTkLabel(t_inner, text="Theme Mode", font=("Segoe UI", 12, "bold"), text_color=t["text_main"])
        lbl_t.pack(anchor="w", pady=(0, 8))
        self._section_labels.append(lbl_t)

        theme_mode_val = "☀️ Light Mode" if is_light else "🌙 Dark Mode"
        self.theme_segment = ctk.CTkSegmentedButton(
            t_inner,
            values=["☀️ Light Mode", "🌙 Dark Mode"],
            command=self._on_theme_changed,
            font=("Segoe UI", 11, "bold"),
            height=34,
            corner_radius=8
        )
        self.theme_segment.set(theme_mode_val)
        self.theme_segment.pack(fill="x")

        # ==============================================================
        # CARD 3: Vendor Filter & Selection (Collapsible Dropdown Accordion)
        # ==============================================================
        self.card_vendor = ctk.CTkFrame(self.scroll_body, fg_color=t["bg_card"], corner_radius=12, border_width=1, border_color=t["border"])
        self.card_vendor.pack(fill="x", pady=(0, 14))

        vnd_inner = ctk.CTkFrame(self.card_vendor, fg_color="transparent")
        vnd_inner.pack(fill="x", padx=16, pady=14)

        # Header of Card 3 (Clickable dropdown header)
        self.vnd_top = ctk.CTkFrame(vnd_inner, fg_color="transparent", cursor="hand2")
        self.vnd_top.pack(fill="x")

        hdr_left = ctk.CTkFrame(self.vnd_top, fg_color="transparent")
        hdr_left.pack(side="left")

        self.vnd_toggle_btn = ctk.CTkButton(
            hdr_left,
            text="▼" if getattr(self, "vendor_expanded", False) else "▶",
            width=26,
            height=26,
            corner_radius=6,
            fg_color=t.get("btn_close_bg", "#e2e8f0" if is_light else "#263056"),
            hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            text_color=t["text_main"],
            font=("Segoe UI", 10, "bold"),
            command=self._toggle_vendor_section
        )
        self.vnd_toggle_btn.pack(side="left", padx=(0, 8))

        lbl_vnd = ctk.CTkLabel(hdr_left, text="🏢 Vendor Filter & Selection", font=("Segoe UI", 12, "bold"), text_color=t["text_main"], cursor="hand2")
        lbl_vnd.pack(side="left")
        self._section_labels.append(lbl_vnd)

        sel_count = len(self.parent.selected_vendors)
        tot_count = len(self.parent.detected_vendors)
        self.vendor_status_badge = ctk.CTkLabel(
            self.vnd_top,
            text=f"{sel_count} of {tot_count} Selected",
            font=("Segoe UI", 10, "bold"),
            text_color=t["primary"] if is_light else t["success"],
            cursor="hand2"
        )
        self.vendor_status_badge.pack(side="right")

        # Clicking anywhere on header toggles the dropdown
        self.vnd_top.bind("<Button-1>", self._toggle_vendor_section)
        lbl_vnd.bind("<Button-1>", self._toggle_vendor_section)
        self.vendor_status_badge.bind("<Button-1>", self._toggle_vendor_section)

        # Collapsible content frame (closed by default)
        self.vnd_collapsible = ctk.CTkFrame(vnd_inner, fg_color="transparent")
        if getattr(self, "vendor_expanded", False):
            self.vnd_collapsible.pack(fill="x", pady=(6, 0))

        sub_vnd = ctk.CTkLabel(self.vnd_collapsible, text="Select which vendor folders are included when searching and syncing orders.", font=("Segoe UI", 10), text_color=t["text_muted"])
        sub_vnd.pack(anchor="w", pady=(8, 8))

        # Action bar: Select/Deselect All, Rescan
        act_row = ctk.CTkFrame(self.vnd_collapsible, fg_color="transparent")
        act_row.pack(fill="x", pady=(0, 10))

        all_selected = (len(self.parent.selected_vendors) == len(self.parent.detected_vendors) and len(self.parent.detected_vendors) > 0)
        self.master_vnd_var = tk.BooleanVar(value=all_selected)

        def _toggle_master():
            val = self.master_vnd_var.get()
            if val:
                self.parent.selected_vendors.update(self.parent.detected_vendors)
            else:
                self.parent.selected_vendors.clear()
            for v, cb in getattr(self, "vendor_checkbox_vars", {}).items():
                cb.set(val)
            self._update_vendor_badge()
            self.parent._save_selected_vendors()

        self.cb_master = ctk.CTkCheckBox(
            act_row,
            text="Select / Deselect All",
            variable=self.master_vnd_var,
            command=_toggle_master,
            font=("Segoe UI", 10, "bold"),
            text_color=t["text_main"]
        )
        self.cb_master.pack(side="left")

        def _rescan():
            self.parent._scan_vendors(keep_selection=True)
            self._rebuild_vendor_list()

        self.btn_rescan_vnd = ctk.CTkButton(
            act_row,
            text="🔄 Rescan",
            width=80,
            height=28,
            command=_rescan,
            font=("Segoe UI", 10, "bold"),
            fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"]
        )
        self.btn_rescan_vnd.pack(side="right")

        # Container for vendor checkboxes
        self.vendor_items_frame = ctk.CTkFrame(self.vnd_collapsible, fg_color=t["bg_input"], corner_radius=8, border_width=1, border_color=t["border"])
        self.vendor_items_frame.pack(fill="x", pady=(0, 4))

        self.vendor_checkbox_vars = {}
        self._rebuild_vendor_list()

        # ==============================================================
        # CARD 4: Version & Updates (Forward Update & Backward Rollback)
        # ==============================================================
        self.card_ver = ctk.CTkFrame(self.scroll_body, fg_color=t["bg_card"], corner_radius=12, border_width=1, border_color=t["border"])
        self.card_ver.pack(fill="x")

        v_inner = ctk.CTkFrame(self.card_ver, fg_color="transparent")
        v_inner.pack(fill="x", padx=16, pady=14)

        # Header of Card 3
        v_top = ctk.CTkFrame(v_inner, fg_color="transparent")
        v_top.pack(fill="x", pady=(0, 10))

        lbl_v = ctk.CTkLabel(v_top, text="Version & Updates", font=("Segoe UI", 12, "bold"), text_color=t["text_main"])
        lbl_v.pack(side="left")
        self._section_labels.append(lbl_v)

        self.ver_status_badge = ctk.CTkLabel(
            v_top,
            text=f"Active: {CURRENT_VERSION}",
            font=("Segoe UI", 10, "bold"),
            text_color=t["success"]
        )
        self.ver_status_badge.pack(side="right")

        # Action Buttons Row (Check for updates, View on GitHub, Update Now)
        action_row = ctk.CTkFrame(v_inner, fg_color="transparent")
        action_row.pack(fill="x", pady=(0, 10))

        self.btn_check_update = ctk.CTkButton(
            action_row,
            text="🔍 Check for Updates",
            command=self._on_check_update_clicked,
            fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            height=32,
            font=("Segoe UI", 10.5)
        )
        self.btn_check_update.pack(side="left", padx=(0, 8))

        self.gh_btn = ctk.CTkButton(
            action_row,
            text="🌐 View on GitHub",
            command=self._open_github_release,
            fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            height=32,
            font=("Segoe UI", 10.5)
        )
        self.gh_btn.pack(side="left")

        # Status / Update Available Button
        has_update = bool(getattr(self.parent, "available_update", None))
        update_info = getattr(self.parent, "available_update", {}) if has_update else {}
        update_tag = update_info.get("tag", "")

        if has_update and update_tag:
            self.btn_status = ctk.CTkButton(
                action_row,
                text=f"🚀 Update Available: {update_tag}",
                state="normal",
                fg_color=t["primary"],
                hover_color=t["primary_hover"],
                text_color="#FFFFFF" if is_light else "#0B1120",
                corner_radius=8,
                height=32,
                font=("Segoe UI", 11, "bold"),
                command=self._open_update_dialog
            )
        else:
            self.btn_status = ctk.CTkButton(
                action_row,
                text="✔️ Up to Date",
                state="disabled",
                fg_color=t["success"],
                hover_color=t["success_hover"],
                text_color="#FFFFFF",
                corner_radius=8,
                height=32,
                font=("Segoe UI", 11, "bold")
            )
        self.btn_status.pack(side="right")

        # Release details textbox
        self.txt_notes = ctk.CTkTextbox(
            v_inner,
            fg_color=t["bg_input"],
            text_color=t["text_main"],
            corner_radius=8,
            border_width=1,
            border_color=t["border"],
            font=("Segoe UI", 10, "bold"),
            wrap="word",
            height=90
        )
        self.txt_notes.pack(fill="x", pady=(0, 12))
        self._load_current_notes()

        # --- Emergency Rollback Sub-section ---
        divider = ctk.CTkFrame(v_inner, height=1, fg_color=t["border"])
        divider.pack(fill="x", pady=(0, 10))

        lbl_rb = ctk.CTkLabel(
            v_inner,
            text="⏪ Rollback to Previous Version (Emergency Safety Hatch)",
            font=("Segoe UI", 11, "bold"),
            text_color=t["text_main"]
        )
        lbl_rb.pack(anchor="w", pady=(0, 6))
        self._section_labels.append(lbl_rb)

        row_rb = ctk.CTkFrame(v_inner, fg_color="transparent")
        row_rb.pack(fill="x")

        rollback_options = self._scan_rollback_versions()
        self.rollback_var = tk.StringVar(value=rollback_options[0])

        self.rollback_menu = ctk.CTkOptionMenu(
            row_rb,
            variable=self.rollback_var,
            values=rollback_options,
            fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
            text_color=t["text_main"],
            button_color=t["primary"],
            button_hover_color=t["primary_hover"],
            corner_radius=8,
            height=32,
            font=("Segoe UI", 10.5)
        )
        self.rollback_menu.pack(side="left", fill="x", expand=True, padx=(0, 8))

        has_valid_rollback = any("Verified Cache" in opt for opt in rollback_options)

        self.btn_rollback = ctk.CTkButton(
            row_rb,
            text="⏪ Switch to Selected Version",
            command=self._on_rollback_clicked,
            state="normal" if has_valid_rollback else "disabled",
            fg_color=t["accent"],
            hover_color=t["accent_hover"],
            text_color="#181825",
            corner_radius=8,
            height=32,
            font=("Segoe UI", 10.5, "bold")
        )
        self.btn_rollback.pack(side="left")

    def _update_vendor_badge(self):
        sel_count = len(self.parent.selected_vendors)
        tot_count = len(self.parent.detected_vendors)
        if hasattr(self, "vendor_status_badge"):
            self.vendor_status_badge.configure(text=f"{sel_count} of {tot_count} Selected")
        if hasattr(self, "master_vnd_var"):
            self.master_vnd_var.set(sel_count == tot_count and tot_count > 0)

    def _rebuild_vendor_list(self):
        for w in self.vendor_items_frame.winfo_children():
            w.destroy()
        self.vendor_checkbox_vars.clear()
        t = self.theme
        is_light = (getattr(self.parent, "theme_name", "light") == "light")
        if not self.parent.detected_vendors:
            lbl = ctk.CTkLabel(self.vendor_items_frame, text="No vendor folders detected in Dropbox Root.", text_color=t["text_muted"], font=("Segoe UI", 10))
            lbl.pack(padx=10, pady=8)
            return

        for vendor in self.parent.detected_vendors:
            var = tk.BooleanVar(value=(vendor in self.parent.selected_vendors))
            self.vendor_checkbox_vars[vendor] = var

            row = ctk.CTkFrame(self.vendor_items_frame, fg_color="transparent")
            row.pack(fill="x", padx=10, pady=4)

            def _on_check(v=vendor, vr=var):
                if vr.get():
                    self.parent.selected_vendors.add(v)
                else:
                    self.parent.selected_vendors.discard(v)
                self._update_vendor_badge()
                self.parent._save_selected_vendors()

            cb = ctk.CTkCheckBox(row, text=vendor, variable=var, command=_on_check, font=("Segoe UI", 10), text_color=t["text_main"])
            cb.pack(side="left")

            def _select_only(v=vendor):
                self.parent.selected_vendors = {v}
                for v_name, cb_var in self.vendor_checkbox_vars.items():
                    cb_var.set(v_name == v)
                self._update_vendor_badge()
                self.parent._save_selected_vendors()

            btn_only = ctk.CTkButton(
                row,
                text="Only",
                width=46,
                height=24,
                font=("Segoe UI", 9.5, "bold"),
                fg_color=t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b"),
                hover_color=t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155"),
                text_color=t["text_muted"],
                border_width=1,
                border_color=t["border"],
                command=_select_only
            )
            btn_only.pack(side="right")
        self._update_vendor_badge()
        if hasattr(self, "_bind_mousewheel_recursive"):
            self._bind_mousewheel_recursive(self.vendor_items_frame)
        if hasattr(self, "scroll_body") and hasattr(self.scroll_body, "_parent_canvas"):
            self.scroll_body._parent_canvas.configure(scrollregion=self.scroll_body._parent_canvas.bbox("all"))

    def _scan_rollback_versions(self):
        v_dir = os.path.join(APP_DIR, "versions")
        found = set()
        if os.path.exists(v_dir):
            for fname in os.listdir(v_dir):
                if fname.lower().endswith(".exe"):
                    m = re.search(r"v\d+\.\d+(?:\.\d+)?", fname, re.IGNORECASE)
                    if m:
                        tag = m.group(0).lower()
                        if tag != CURRENT_VERSION.lower():
                            found.add(tag)
        sorted_tags = sorted(list(found), key=lambda x: [int(p) for p in re.findall(r"\d+", x)], reverse=True)
        return [f"{tag} (Verified Cache)" for tag in sorted_tags] if sorted_tags else ["No previous versions cached"]

    def _on_rollback_clicked(self):
        choice = self.rollback_var.get()
        m = re.search(r"v\d+\.\d+(?:\.\d+)?", choice, re.IGNORECASE)
        if not m:
            messagebox.showwarning("Invalid Selection", "Please select a valid cached version.", parent=self)
            return
        tag = m.group(0).lower()

        v_dir = os.path.join(APP_DIR, "versions")
        matched_path = None
        if os.path.exists(v_dir):
            for fname in os.listdir(v_dir):
                if fname.lower().endswith(".exe") and tag in fname.lower():
                    matched_path = os.path.join(v_dir, fname)
                    break

        if not matched_path or not os.path.exists(matched_path):
            messagebox.showerror("Error", f"Executable for {tag} not found in versions folder.", parent=self)
            return

        confirm = messagebox.askyesno(
            "Confirm Rollback",
            f"Are you sure you want to rollback to {tag}?\n\n"
            f"Path OrderSync Pro will replace the active executable and immediately restart into {tag}.",
            parent=self
        )
        if not confirm:
            return

        target_exe = os.path.join(APP_DIR, "Path_OrderSync_Pro.exe")
        legacy_exe = os.path.join(APP_DIR, "QC_Batch_Loader.exe")
        swap_bat = os.path.join(APP_DIR, "_swap_version.bat")

        try:
            with open(swap_bat, "w", encoding="utf-8") as f:
                f.write(f"""@echo off
timeout /t 1 /nobreak >nul
copy /Y "{matched_path}" "{target_exe}" >nul
copy /Y "{matched_path}" "{legacy_exe}" >nul
start "" "{target_exe}"
del "%~f0"
""")
            subprocess.Popen(["cmd.exe", "/c", swap_bat], creationflags=0x08000000 if os.name == "nt" else 0)
            self.parent.destroy()
        except Exception as e:
            messagebox.showerror("Rollback Failed", f"Failed to perform rollback:\n{e}", parent=self)

    def _on_check_update_clicked(self):
        self.btn_check_update.configure(state="disabled", text="⏳ Checking...")
        def _done():
            if self.winfo_exists():
                self.btn_check_update.configure(state="normal", text="🔍 Check for Updates")
                has_update = bool(getattr(self.parent, "available_update", None))
                update_info = getattr(self.parent, "available_update", {}) if has_update else {}
                update_tag = update_info.get("tag", "")
                t = self.theme
                is_light = (getattr(self.parent, "theme_name", "light") == "light")
                if has_update and update_tag:
                    self.btn_status.configure(
                        text=f"🚀 Update Available: {update_tag}",
                        state="normal",
                        fg_color=t["primary"],
                        text_color="#FFFFFF" if is_light else "#0B1120",
                        command=self._open_update_dialog
                    )
                else:
                    self.btn_status.configure(
                        text="✔️ Up to Date",
                        state="disabled",
                        fg_color=t["success"],
                        text_color="#FFFFFF"
                    )
        check_for_updates(self.parent, silent=False)
        self.after(2000, _done)

    def _browse_path(self):
        cur = self.path_entry_var.get()
        chosen = filedialog.askdirectory(initialdir=cur if os.path.isdir(cur) else "C:/", parent=self)
        if chosen:
            self.path_entry_var.set(chosen)
            self._auto_save_path(chosen)

    def _open_dropbox_folder(self):
        if hasattr(self.parent, "_open_dropbox_folder"):
            self.parent._open_dropbox_folder()

    def _on_path_entry_focusout(self, event=None):
        val = self.path_entry_var.get().strip()
        if val and os.path.isdir(val):
            self._auto_save_path(val)

    def _auto_save_path(self, path):
        if not path or not os.path.isdir(path):
            return
        self.parent.path_var.set(path)
        self.parent.config_data["dropbox_path"] = path
        if hasattr(self.parent, "_save_selected_vendors"):
            try:
                import json
                with open(os.path.join(APP_DIR, "config.json"), "w", encoding="utf-8") as f:
                    json.dump(self.parent.config_data, f, indent=2)
            except Exception:
                pass
        self.parent._scan_vendors()
        self.parent._update_storage_metrics()

    def _browse_ftp_path(self):
        cur = self.ftp_entry_var.get()
        init_d = cur if os.path.isdir(cur) else "C:/"
        chosen = filedialog.askdirectory(title="Select FTP / Synology NAS Root Directory", initialdir=init_d, parent=self)
        if chosen:
            self.ftp_entry_var.set(chosen)
            if hasattr(self, "ftp_entry") and hasattr(self.ftp_entry, "cget"):
                try:
                    cur_vals = list(self.ftp_entry.cget("values"))
                    if chosen not in cur_vals:
                        cur_vals.append(chosen)
                        self.ftp_entry.configure(values=cur_vals)
                except Exception:
                    pass
            self._auto_save_ftp_path(chosen)

    def _open_ftp_folder(self):
        val = self.ftp_entry_var.get().strip()
        if val and os.path.isdir(val):
            try:
                os.startfile(val)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open FTP/NAS folder:\n{e}", parent=self)
        else:
            messagebox.showwarning("Not Found", "Specified FTP/NAS directory does not exist or is unreachable.", parent=self)

    def _on_ftp_combo_selected(self, choice):
        if choice:
            self._auto_save_ftp_path(choice)

    def _on_ftp_entry_focusout(self, event=None):
        val = self.ftp_entry_var.get().strip()
        if val:
            self._auto_save_ftp_path(val)

    def _auto_save_ftp_path(self, path):
        if not path:
            return
        if hasattr(self.parent, "ftp_path"):
            self.parent.ftp_path = path
        self.parent.config_data["ftp_path"] = path
        try:
            with open(os.path.join(APP_DIR, "config.json"), "w", encoding="utf-8") as f:
                json.dump(self.parent.config_data, f, indent=2)
        except Exception:
            pass
        if hasattr(self.parent, "get_ftp_index"):
            self.parent.get_ftp_index(force_refresh=True)

    def _on_theme_changed(self, choice):
        new_theme = "light" if "Light" in choice else "dark"
        if getattr(self.parent, "theme_name", "") != new_theme:
            # Smooth real-time switch without freezing
            self.after(20, lambda nt=new_theme: self._apply_new_theme(nt))

    def _apply_new_theme(self, new_theme):
        self.parent._set_theme(new_theme)
        # Keep SettingsDialog visible above main app without forcing system-wide topmost
        try:
            self.deiconify()
            self.attributes("-topmost", False)
            self.lift()
            self.focus_force()
        except Exception:
            pass

    def _apply_dialog_theme(self, t):
        self.theme = t
        is_light = (getattr(self.parent, "theme_name", "light") == "light")
        btn_bg = t.get("btn_secondary_bg", "#ffffff" if is_light else "#1e293b")
        btn_hover = t.get("btn_secondary_hover", "#f1f5f9" if is_light else "#334155")

        self.configure(fg_color=t["bg_canvas"])
        cards = [getattr(self, "card_path", None), getattr(self, "card_ftp", None), getattr(self, "card_theme", None), getattr(self, "card_vendor", None), getattr(self, "card_ver", None)]
        for c in cards:
            if c and isinstance(c, ctk.CTkFrame) and c.winfo_exists():
                c.configure(fg_color=t["bg_card"], border_color=t["border"])

        if hasattr(self, "vnd_toggle_btn") and self.vnd_toggle_btn.winfo_exists():
            self.vnd_toggle_btn.configure(
                fg_color=t.get("btn_close_bg", "#e2e8f0" if is_light else "#263056"),
                hover_color=btn_hover,
                text_color=t["text_main"]
            )

        if hasattr(self, "vendor_status_badge") and self.vendor_status_badge.winfo_exists():
            self.vendor_status_badge.configure(text_color=t["primary"] if is_light else t["success"])

        if hasattr(self, "vendor_items_frame") and self.vendor_items_frame.winfo_exists():
            self.vendor_items_frame.configure(fg_color=t["bg_input"], border_color=t["border"])

        if hasattr(self, "btn_rescan_vnd") and self.btn_rescan_vnd.winfo_exists():
            self.btn_rescan_vnd.configure(fg_color=btn_bg, hover_color=btn_hover, text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "cb_master") and self.cb_master.winfo_exists():
            self.cb_master.configure(text_color=t["text_main"])

        for lbl in getattr(self, "_section_labels", []):
            if lbl and lbl.winfo_exists():
                lbl.configure(text_color=t["text_main"])

        if hasattr(self, "path_entry") and self.path_entry.winfo_exists():
            self.path_entry.configure(fg_color=t["bg_input"], text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "browse_btn") and self.browse_btn.winfo_exists():
            self.browse_btn.configure(fg_color=btn_bg, hover_color=btn_hover, text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "open_dropbox_btn") and self.open_dropbox_btn.winfo_exists():
            self.open_dropbox_btn.configure(fg_color=btn_bg, hover_color=btn_hover, text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "ftp_entry") and self.ftp_entry.winfo_exists():
            self.ftp_entry.configure(
                fg_color=t["bg_input"],
                text_color=t["text_main"],
                border_color=t["border"],
                button_color=btn_bg,
                button_hover_color=btn_hover,
                dropdown_fg_color=t["bg_card"],
                dropdown_text_color=t["text_main"],
                dropdown_hover_color=t.get("tree_select", "#dbeafe" if is_light else "#222d52")
            )

        if hasattr(self, "ftp_browse_btn") and self.ftp_browse_btn.winfo_exists():
            self.ftp_browse_btn.configure(fg_color=btn_bg, hover_color=btn_hover, text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "open_ftp_btn") and self.open_ftp_btn.winfo_exists():
            self.open_ftp_btn.configure(fg_color=btn_bg, hover_color=btn_hover, text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "txt_notes") and self.txt_notes.winfo_exists():
            self.txt_notes.configure(fg_color=t["bg_input"], text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "ver_status_badge") and self.ver_status_badge.winfo_exists():
            self.ver_status_badge.configure(text_color=t["success"])

        if hasattr(self, "gh_btn") and self.gh_btn.winfo_exists():
            self.gh_btn.configure(fg_color=btn_bg, hover_color=btn_hover, text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "btn_check_update") and self.btn_check_update.winfo_exists():
            self.btn_check_update.configure(fg_color=btn_bg, hover_color=btn_hover, text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "rollback_menu") and self.rollback_menu.winfo_exists():
            self.rollback_menu.configure(fg_color=btn_bg, text_color=t["text_main"], button_color=t["primary"], button_hover_color=t["primary_hover"])

        if hasattr(self, "btn_rollback") and self.btn_rollback.winfo_exists():
            self.btn_rollback.configure(fg_color=t["accent"], hover_color=t["accent_hover"], text_color="#181825")

    def _load_current_notes(self):
        self.txt_notes.delete("1.0", "end")
        lines = [
            f"=== {APP_NAME} {CURRENT_VERSION} ===",
            "",
            "• Direct FTP & Synology NAS Fallback integration.",
            "• High-speed IP address presets with ComboBox dropdown in Settings.",
            "• 1-Click native Windows Explorer opening for FTP orders.",
            "• Clean, modern light & dark user interface.",
            "• Direct 1-click 'Open Dropbox' on main dashboard.",
            "• Streamlined Settings with automatic path detection.",
            "• Live update alerts with blinking notification & Settings red dot.",
            "• High-speed parallel multi-vendor indexing & space optimizer."
        ]
        nl = chr(10)
        self.txt_notes.insert("1.0", nl.join(lines))

    def _open_github_release(self):
        webbrowser.open(f"https://github.com/{GITHUB_REPO}/releases")

    def _open_update_dialog(self):
        update_info = getattr(self.parent, "available_update", None)
        if update_info:
            UpdateDialog(
                self.parent,
                latest_tag=update_info.get("tag", CURRENT_VERSION),
                current_ver=CURRENT_VERSION,
                release_body=update_info.get("body", "Bug fixes and improvements."),
                download_url=update_info.get("download_url", "")
            )

    def _on_destroy_event(self, event=None):
        if event is None or event.widget == self:
            if getattr(self.parent, "settings_dialog", None) == self:
                self.parent.settings_dialog = None

    def _bring_to_front(self):
        try:
            if self.winfo_exists():
                self.deiconify()
                self.lift()
                self.focus_force()
        except Exception:
            pass

    def _on_close(self):
        if getattr(self.parent, "settings_dialog", None) == self:
            self.parent.settings_dialog = None
        try:
            self.destroy()
        except Exception:
            pass


class QCBatchLoaderApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title(f"{APP_NAME} {CURRENT_VERSION}")

        # Responsive auto-fit window sizing to prevent cropping of any dashboard content
        try:
            sw = self.winfo_screenwidth()
            sh = self.winfo_screenheight()
            win_w = min(max(1240, int(sw * 0.82)), int(sw * 0.95)) if sw > 1200 else max(sw - 40, 1000)
            win_h = min(max(720, int(sh * 0.80)), int(sh * 0.92)) if sh > 700 else max(sh - 60, 600)
            pos_x = max(0, (sw - win_w) // 2)
            pos_y = max(0, (sh - win_h) // 2)
            self.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")
            self.minsize(min(980, max(sw - 40, 880)), min(560, max(sh - 60, 500)))
        except Exception:
            self.geometry("1200x680")
            self.minsize(980, 560)

        # Set taskbar/window icon

        try:

            if os.path.exists(APP_ICON_PATH):

                self.iconbitmap(APP_ICON_PATH)

        except Exception:

            pass

        self.config_data = load_config()

        self.theme_name = self.config_data.get("theme", "light")

        ctk.set_appearance_mode(self.theme_name)

        ctk.set_default_color_theme("blue")

        self.theme = BRAND_THEMES.get(self.theme_name, BRAND_THEMES["light"])

        self.configure(fg_color=self.theme["bg_canvas"])

        # Threading & Process Control state

        self.is_running = False

        self.is_paused = False

        self.stop_requested = False

        self.pause_event = threading.Event()

        self.pause_event.set()

        self.paused_order_ids = set()

        self.stopped_order_ids = set()

        # Thread-safe UI Dispatcher
        self.ui_queue = queue.Queue()
        self._check_ui_queue()

        # Vendor Selector state

        self.detected_vendors = []

        self.selected_vendors = set()

        self.vendor_popup = None

        self.vendor_check_vars = {}

        self.vendor_row_widgets = {}

        # Lookups and caches

        self.resolved_orders = {}

        self.table_items = {}

        self.search_var = tk.StringVar(value="")

        # FTP / Synology NAS state
        self.ftp_path = self.config_data.get("ftp_path", DEFAULT_FTP_PATH)
        self.ftp_enabled = self.config_data.get("ftp_enabled", True)
        self.ftp_index = {}
        self.ftp_index_time = 0

        # Advanced V1.5 / V1.6 features state

        self.order_file_whitelists = {}

        self.drawer_open = True

        self.input_cleaned = False

        self.order_checkboxes = {}

        self.master_checked = False

        self.available_update = None

        self.unread_notifications = 0

        self._scan_vendors()

        self._setup_style()

        self._create_checkbox_icons()

        self._create_widgets()

        self._update_order_count()

        self._update_leftover_badge()

        self._update_storage_metrics()

        # Real-time Update System: Initial check, periodic polling, and first-launch guide

        self.after(2500, lambda: check_for_updates(self, silent=True))

        self.after(3600000, self._periodic_update_check)

        self.after(1200, self._check_first_launch_whats_new)

    def _check_ui_queue(self):
        try:
            while True:
                task = self.ui_queue.get_nowait()
                try:
                    task()
                except Exception:
                    pass
        except queue.Empty:
            pass
        finally:
            try:
                self.after(40, self._check_ui_queue)
            except Exception:
                pass

    def dispatch_ui(self, func):
        """Thread-safe dispatch of any function or UI update to the main GUI thread."""
        self.ui_queue.put(func)

    def _create_checkbox_icons(self):
        """
        Generates modern rounded rectangle checkbox icons (18x18px)
        centered within a 38px column canvas with anti-aliasing (supersampled at 4x)
        ensuring perfect horizontal center alignment across both header and rows.
        """
        is_light = (getattr(self, "theme_name", "light") == "light")
        t = getattr(self, "theme", BRAND_THEMES["light"])

        border_col = (203, 213, 225, 255) if is_light else (71, 85, 105, 255)
        unchecked_bg = (255, 255, 255, 255) if is_light else (26, 36, 54, 255)
        primary_hex = t.get("primary", "#1E2565") if is_light else t.get("success", "#10B981")

        def _hex_to_rgba(h, alpha=255):
            h = h.lstrip("#")
            return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)

        checked_bg = _hex_to_rgba(primary_hex)
        check_mark_col = (255, 255, 255, 255)

        size = 18
        col_w = 38
        scale = 4
        canvas_size = (col_w * scale, size * scale)
        r = int(3.5 * scale)
        margin = int(1.5 * scale)
        border_w = max(1, int(1.3 * scale))
        x_off = ((col_w - size) // 2) * scale

        resample_filter = getattr(getattr(Image, 'Resampling', None), 'LANCZOS', getattr(Image, 'LANCZOS', Image.BICUBIC))

        # 1. Unchecked Box (Centered in 38px width)
        img_un = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
        draw_un = ImageDraw.Draw(img_un)
        box = [x_off + margin, margin, x_off + size * scale - margin, size * scale - margin]
        draw_un.rounded_rectangle(box, radius=r, fill=unchecked_bg, outline=border_col, width=border_w)
        img_un_scaled = img_un.resize((col_w, size), resample_filter)
        self.chk_unchecked_img = ImageTk.PhotoImage(img_un_scaled)

        # 2. Checked Box (Centered in 38px width)
        img_ck = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
        draw_ck = ImageDraw.Draw(img_ck)
        draw_ck.rounded_rectangle(box, radius=r, fill=checked_bg, outline=checked_bg, width=border_w)

        # Crisp checkmark coordinates centered in box
        p1 = (x_off + margin + 3.8 * scale, margin + 7.8 * scale)
        p2 = (x_off + margin + 6.8 * scale, margin + 11.2 * scale)
        p3 = (x_off + margin + 12.0 * scale, margin + 4.6 * scale)
        ck_width = max(1, int(2.0 * scale))
        draw_ck.line([p1, p2, p3], fill=check_mark_col, width=ck_width, joint="curve")
        img_ck_scaled = img_ck.resize((col_w, size), resample_filter)
        self.chk_checked_img = ImageTk.PhotoImage(img_ck_scaled)

        # Master Checkbox Icons (Centered in 38px width)
        header_bg = (248, 250, 252, 255) if is_light else (30, 41, 59, 255)
        img_m_un = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
        draw_m_un = ImageDraw.Draw(img_m_un)
        draw_m_un.rounded_rectangle(box, radius=r, fill=header_bg, outline=border_col, width=border_w)
        img_m_un_scaled = img_m_un.resize((col_w, size), resample_filter)
        self.chk_master_unchecked_img = ImageTk.PhotoImage(img_m_un_scaled)
        self.chk_master_checked_img = self.chk_checked_img

    def _setup_style(self):

        t = self.theme

        is_light = (self.theme_name == "light")

        self.configure(fg_color=t["bg_canvas"])

        self.style = ttk.Style(self)

        self.style.theme_use("clam")

        # Custom Treeview Item layout with Treeitem.border for button/badge card appearance
        self.style.layout("Custom.Treeview.Item", [
            ('Treeitem.padding', {'sticky': 'nswe', 'children': [
                ('Treeitem.border', {'sticky': 'nswe', 'children': [
                    ('Treeitem.image', {'side': 'left', 'sticky': ''}),
                    ('Treeitem.text', {'side': 'left', 'sticky': ''})
                ]})
            ]})
        ])

        # Custom Treeview Heading layout to ensure header checkbox is on the LEFT of the text
        heading_layout = [
            ('Treeheading.cell', {'sticky': 'nswe', 'children': [
                ('Treeheading.border', {'sticky': 'nswe', 'children': [
                    ('Treeheading.padding', {'sticky': 'nswe', 'children': [
                        ('Treeheading.image', {'side': 'left', 'sticky': ''}),
                        ('Treeheading.text', {'side': 'left', 'sticky': ''})
                    ]})
                ]})
            ]})
        ]
        self.style.layout("Custom.Treeview.Heading", heading_layout)
        self.style.layout("Treeview.Heading", heading_layout)

        # Configure Custom.Treeview

        self.style.configure(

            "Custom.Treeview",

            background=t["bg_card"],

            foreground="#1F1D2F" if is_light else t["text_main"],

            fieldbackground=t["bg_card"],

            rowheight=34,

            font=("Segoe UI", 10),

            borderwidth=1,

            relief="solid",

            bordercolor=t["border"],

            lightcolor=t["border"],

            darkcolor=t["border"],

            indent=0

        )

        self.style.configure(

            "Custom.Treeview.Heading",

            background="#F8FAFC" if is_light else "#1E293B",

            foreground=t["text_muted"],

            font=("Segoe UI", 10, "bold"),

            relief="flat",

            borderwidth=0

        )

        self.style.map(

            "Custom.Treeview",

            background=[("selected", t["tree_select"])],

            foreground=[("selected", t["tree_select_fg"])]

        )

        # Color Palette tokens

        self.bg_color = t["bg_canvas"]

        self.card_bg = t["bg_card"]

        self.card_border = t["border"]

        self.accent_blue = t["secondary"]

        self.accent_green = t["success"]

        self.accent_orange = t["accent"]

        self.accent_red = t["danger"]

        self.text_main = t["text_main"]

        self.text_muted = t["text_muted"]

    def get_ftp_index(self, force_refresh=False):
        """Returns the in-memory FTP/NAS index, refreshing if forced or older than 30 seconds."""
        now = time.time()
        if force_refresh or not self.ftp_index or (now - getattr(self, "ftp_index_time", 0) > 300):
            p = getattr(self, "ftp_path", DEFAULT_FTP_PATH)
            if getattr(self, "ftp_enabled", True) and p and os.path.isdir(p):
                self.ftp_index = build_ftp_index(p)
                self.ftp_index_time = now
            else:
                self.ftp_index = {}
        return self.ftp_index

    def _scan_vendors(self, keep_selection=False):

        """Scans the Dropbox root folder for all vendor directories."""

        base_path = self.path_var.get() if hasattr(self, "path_var") else self.config_data.get("dropbox_path") or DEFAULT_DROPBOX_PATH

        vendors = []

        if base_path and os.path.isdir(base_path):

            try:

                vendors = [

                    d for d in os.listdir(base_path)

                    if not d.startswith(".") and os.path.isdir(os.path.join(base_path, d))

                ]

                vendors.sort(key=lambda x: x.lower())

            except Exception:

                vendors = []

        self.detected_vendors = vendors

        if not keep_selection or not self.selected_vendors:

            saved_sel = self.config_data.get("selected_vendors")

            if saved_sel and isinstance(saved_sel, list):

                valid_saved = {v for v in saved_sel if v in self.detected_vendors}

                self.selected_vendors = valid_saved if valid_saved else set(self.detected_vendors)

            else:

                self.selected_vendors = set(self.detected_vendors)

        else:

            self.selected_vendors = {v for v in self.selected_vendors if v in self.detected_vendors}

            if not self.selected_vendors and self.detected_vendors:

                self.selected_vendors = set(self.detected_vendors)

        if hasattr(self, "vendor_btn"):

            self._update_vendor_btn_label()

    def _update_vendor_btn_label(self):

        """Updates the vendor dropdown button text and styling based on active selection."""

        if not hasattr(self, "vendor_btn"):

            return

        total = len(self.detected_vendors)

        sel_count = len(self.selected_vendors)

        if total == 0:

            self.vendor_btn.config(text="🏢 Vendors: None Found ▼", bg=self.theme["border"], fg=self.theme["text_muted"])

            if hasattr(self, "vendor_reset_btn"):

                self.vendor_reset_btn.pack_forget()

        elif sel_count == total:

            self.vendor_btn.config(text=f"🏢 Vendors: All ({total}) ▼", bg=self.theme["bg_card"], fg=self.theme["text_main"])

            if hasattr(self, "vendor_reset_btn"):

                self.vendor_reset_btn.pack_forget()

        elif sel_count == 1:

            single = next(iter(self.selected_vendors))

            self.vendor_btn.config(text=f"🏢 Vendors: {single} (1/{total}) ▼", bg=self.theme["accent"], fg="#0f172a")

            if hasattr(self, "vendor_reset_btn"):

                self.vendor_reset_btn.pack(side="left", padx=(0, 8), pady=4, after=self.vendor_btn)

        elif sel_count == 0:

            self.vendor_btn.config(text=f"🏢 Vendors: None (0/{total}) ⚠️ ▼", bg=self.theme["danger"], fg="#ffffff")

            if hasattr(self, "vendor_reset_btn"):

                self.vendor_reset_btn.pack(side="left", padx=(0, 8), pady=4, after=self.vendor_btn)

        else:

            names = sorted(list(self.selected_vendors))

            short = f"{names[0]}, {names[1]}" if len(names) == 2 else f"{names[0]} +{sel_count - 1} more"

            self.vendor_btn.config(text=f"🏢 Vendors: {sel_count} Selected ▼", bg=self.theme["accent"], fg="#0f172a")

            if hasattr(self, "vendor_reset_btn"):

                self.vendor_reset_btn.pack(side="left", padx=(0, 8), pady=4, after=self.vendor_btn)

    def _reset_vendor_filter(self):

        """Resets active vendor selection to all detected vendors."""

        self.selected_vendors = set(self.detected_vendors)

        for v_name, var in self.vendor_check_vars.items():

            var.set(True)

        self._save_selected_vendors()

        self._update_vendor_btn_label()

        self.status_var.set(f"Vendor filter reset: All {len(self.detected_vendors)} vendors active.")

    def _close_vendor_popup(self, event=None):
        if self.vendor_popup and self.vendor_popup.winfo_exists():
            try:
                self.vendor_popup.destroy()
            except Exception:
                pass
        self.vendor_popup = None
        self._vendor_click_active = False

    def _toggle_vendor_popup(self):
        """Displays a multi-select dropdown popup directly beneath the Vendor button."""
        if self.vendor_popup and self.vendor_popup.winfo_exists():
            self._close_vendor_popup()
            return

        t = self.theme
        is_light = (self.theme_name == "light")

        self.vendor_popup = tk.Toplevel(self)
        self.vendor_popup.wm_overrideredirect(True)
        self.vendor_popup.configure(bg=t["bg_card"], bd=1, relief="solid")

        x = self.vendor_btn.winfo_rootx()
        y = self.vendor_btn.winfo_rooty() + self.vendor_btn.winfo_height() + 2
        self.vendor_popup.geometry(f"+{x}+{y}")

        # Search bar inside popup
        search_frame = tk.Frame(self.vendor_popup, bg=t["bg_card"])
        search_frame.pack(fill="x", padx=8, pady=(6, 2))

        tk.Label(search_frame, text="🔍", bg=t["bg_card"], fg=t["text_muted"], font=("Segoe UI", 10)).pack(side="left", padx=(0, 4))

        search_var = tk.StringVar()
        search_entry = tk.Entry(
            search_frame, textvariable=search_var, bg=t["bg_input"], fg=t["text_main"],
            insertbackground=t["text_main"], relief="flat", font=("Segoe UI", 10), width=26
        )
        search_entry.pack(side="left", fill="x", expand=True, ipady=2)

        # Action Buttons
        act_frame = tk.Frame(self.vendor_popup, bg=t["bg_card"])
        act_frame.pack(fill="x", padx=8, pady=(2, 4))

        all_sel = (len(self.selected_vendors) == len(self.detected_vendors) and len(self.detected_vendors) > 0)
        self.master_vendor_var = tk.BooleanVar(value=all_sel)

        def toggle_master():
            is_checked = self.master_vendor_var.get()
            if is_checked:
                self.selected_vendors.update(self.detected_vendors)
                for var in self.vendor_check_vars.values():
                    var.set(True)
            else:
                self.selected_vendors.clear()
                for var in self.vendor_check_vars.values():
                    var.set(False)

            self._update_vendor_btn_label()
            update_status_label()
            self._save_selected_vendors()

        master_cb = tk.Checkbutton(
            act_frame,
            text="Select / Deselect All",
            variable=self.master_vendor_var,
            command=toggle_master,
            bg=t["bg_card"],
            fg=t["text_main"],
            selectcolor=t["bg_card"],
            activebackground=t["bg_card"],
            activeforeground=t["primary"],
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        )
        master_cb.pack(side="left", padx=(0, 4))

        def rescan():
            self._scan_vendors(keep_selection=True)
            self._close_vendor_popup()
            self._toggle_vendor_popup()

        tk.Button(act_frame, text="🔄", command=rescan, bg=t.get("btn_close_bg", "#e2e8f0"), fg=t["primary"] if is_light else t["secondary"], relief="flat", font=("Segoe UI", 9), padx=6, pady=2).pack(side="left", padx=2)
        tk.Button(act_frame, text="✕ Done", command=self._close_vendor_popup, bg=t["primary"], fg=t.get("primary_text", "#ffffff"), relief="flat", font=("Segoe UI", 9, "bold"), padx=10, pady=2).pack(side="right")

        # Scrollable list
        canvas_frame = tk.Frame(self.vendor_popup, bg=t["bg_input"])
        canvas_frame.pack(fill="both", expand=True, padx=8, pady=4)

        canvas_height = min(max(len(self.detected_vendors) * 28, 60), 240)
        canvas = tk.Canvas(canvas_frame, bg=t["bg_input"], highlightthickness=0, height=canvas_height, width=270)
        scrollbar = tk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg=t["bg_input"])

        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw", width=252)
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        def _on_mousewheel(e):
            step = int(-1 * (e.delta / 120))
            canvas.yview_scroll(step, "units")

        self.vendor_popup.bind("<MouseWheel>", _on_mousewheel)
        canvas_frame.bind("<MouseWheel>", _on_mousewheel)
        canvas.bind("<MouseWheel>", _on_mousewheel)
        scroll_frame.bind("<MouseWheel>", _on_mousewheel)

        self.vendor_check_vars.clear()
        self.vendor_row_widgets.clear()

        for v in self.detected_vendors:
            row = tk.Frame(scroll_frame, bg=t["bg_input"])
            row.pack(fill="x", pady=1)
            row.bind("<MouseWheel>", _on_mousewheel)
            self.vendor_row_widgets[v] = row

            var = tk.BooleanVar(value=(v in self.selected_vendors))
            self.vendor_check_vars[v] = var

            def on_toggle(v_name=v, v_var=var):
                if v_var.get():
                    self.selected_vendors.add(v_name)
                else:
                    self.selected_vendors.discard(v_name)

                all_checked = (len(self.selected_vendors) == len(self.detected_vendors) and len(self.detected_vendors) > 0)
                self.master_vendor_var.set(all_checked)
                self._update_vendor_btn_label()
                update_status_label()
                self._save_selected_vendors()

            cb = tk.Checkbutton(
                row, text=v, variable=var, command=on_toggle,
                bg=t["bg_input"], fg=t["text_main"], selectcolor=t["bg_input"],
                activebackground=t["bg_input"], activeforeground=t["primary"],
                anchor="w", font=("Segoe UI", 9)
            )
            cb.pack(side="left", fill="x", expand=True)
            cb.bind("<MouseWheel>", _on_mousewheel)

            def select_only(v_name=v):
                self.selected_vendors.clear()
                self.selected_vendors.add(v_name)
                for name, chk in self.vendor_check_vars.items():
                    chk.set(name == v_name)
                self.master_vendor_var.set(len(self.detected_vendors) == 1)
                self._update_vendor_btn_label()
                update_status_label()
                self._save_selected_vendors()

            only_btn = tk.Button(
                row, text="Only", command=select_only,
                bg=t.get("btn_close_bg", "#e2e8f0"), fg=t["primary"] if is_light else t["secondary"],
                activebackground=t["border"], activeforeground=t["text_main"],
                relief="flat", font=("Segoe UI", 9, "bold"), padx=6, pady=1
            )
            only_btn.pack(side="right", padx=2)
            only_btn.bind("<MouseWheel>", _on_mousewheel)

        def on_search(event=None):
            q = search_var.get().strip().lower()
            for v_name, w in self.vendor_row_widgets.items():
                if not q or q in v_name.lower():
                    w.pack(fill="x", pady=1)
                else:
                    w.pack_forget()

        search_entry.bind("<KeyRelease>", on_search)

        # Bottom status label
        b_frame = tk.Frame(self.vendor_popup, bg=t["bg_card"])
        b_frame.pack(fill="x", padx=8, pady=(2, 6))

        status_lbl = tk.Label(b_frame, text="", bg=t["bg_card"], fg=t["text_muted"], font=("Segoe UI", 9))
        status_lbl.pack(side="left")

        def update_status_label():
            status_lbl.config(text=f"{len(self.selected_vendors)} of {len(self.detected_vendors)} selected")

        update_status_label()

        self._vendor_click_active = True

        def _on_outside_click(event):
            if not getattr(self, "_vendor_click_active", False):
                return
            if self.vendor_popup and self.vendor_popup.winfo_exists():
                x, y = event.x_root, event.y_root
                px, py = self.vendor_popup.winfo_rootx(), self.vendor_popup.winfo_rooty()
                pw, ph = self.vendor_popup.winfo_width(), self.vendor_popup.winfo_height()
                bx, by = self.vendor_btn.winfo_rootx(), self.vendor_btn.winfo_rooty()
                bw, bh = self.vendor_btn.winfo_width(), self.vendor_btn.winfo_height()
                if not (px <= x <= px + pw and py <= y <= py + ph) and not (bx <= x <= bx + bw and by <= y <= by + bh):
                    self._close_vendor_popup()

        if not hasattr(self, "_vendor_outside_bound") or not self._vendor_outside_bound:
            self._vendor_outside_bound = True
            self.bind_all("<Button-1>", _on_outside_click, add="+")

    def _save_selected_vendors(self):

        try:

            self.config_data["selected_vendors"] = list(self.selected_vendors)

            save_config(self.config_data)

        except Exception:

            pass

    def _create_widgets(self):

        t = self.theme

        is_light = (self.theme_name == "light")

        # 1. Top Header Bar

        header = ctk.CTkFrame(self, fg_color="transparent")

        header.pack(fill="x", padx=16, pady=(10, 4))

        title_row = ctk.CTkFrame(header, fg_color="transparent")

        title_row.pack(side="left")

        # App Header Brand Logo

        self.header_logo_img = None

        if os.path.exists(LOGO_HEADER_PATH):

            try:

                from PIL import Image

                self.header_logo_img = ctk.CTkImage(

                    light_image=Image.open(LOGO_HEADER_PATH),

                    dark_image=Image.open(LOGO_HEADER_PATH),

                    size=(34, 34)

                )

                ctk.CTkLabel(title_row, text="", image=self.header_logo_img).pack(side="left", padx=(0, 8))

            except Exception:

                pass

        else:

            pass

        text_col = ctk.CTkFrame(title_row, fg_color="transparent")

        text_col.pack(side="left")

        title_head = ctk.CTkFrame(text_col, fg_color="transparent")

        title_head.pack(anchor="w")

        self.app_title_lbl = ctk.CTkLabel(title_head, text=APP_NAME, font=("Segoe UI", 16, "bold"), text_color=t["text_main"])
        self.app_title_lbl.pack(side="left")

        self.app_ver_lbl = ctk.CTkLabel(title_head, text=CURRENT_VERSION, font=("Segoe UI", 10, "bold"), text_color="#FFFFFF" if is_light else "#0B1120", fg_color=t["primary"], corner_radius=8, padx=8, pady=2)
        self.app_ver_lbl.pack(side="left", padx=8)
        self.app_ver_lbl.configure(cursor="hand2")
        self.app_ver_lbl.bind("<Button-1>", lambda e: WhatsNewDialog(self, CURRENT_VERSION))

        self.app_tagline_lbl = ctk.CTkLabel(text_col, text=APP_TAGLINE, font=("Segoe UI", 10.5), text_color=t["text_muted"])
        self.app_tagline_lbl.pack(anchor="w")

        # Header Right Actions

        header_actions = ctk.CTkFrame(header, fg_color="transparent")

        header_actions.pack(side="right")

        self._settings_icon = self._load_ctk_icon("Settings.png", size=(15, 15))
        self.settings_btn = ctk.CTkButton(
            header_actions,
            text="Settings",
            image=self._settings_icon,
            compound="left",
            command=self._open_settings,
            fg_color=t.get("btn_secondary_bg", "#FFFFFF" if is_light else "#1E293B"),
            hover_color=t.get("btn_secondary_hover", "#F1F5F9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=96,
            height=32,
            font=("Segoe UI", 10.5, "bold")
        )
        self.settings_btn.pack(side="right")

        # Prominent Header Update Pill (Visible only when an update is available)
        self.header_update_btn = ctk.CTkButton(
            header_actions,
            text="🚀 Update Ready",
            command=self._open_update_from_header,
            fg_color=t["primary"],
            hover_color=t["primary_hover"],
            text_color="#FFFFFF" if is_light else "#0B1120",
            corner_radius=8,
            height=32,
            font=("Segoe UI", 10.5, "bold")
        )
        # Initially hidden until update is detected

        self.notification_btn = ctk.CTkButton(
            header_actions,
            text="🔔 Alerts",
            command=self._open_notification_center,
            fg_color=t.get("btn_secondary_bg", "#FFFFFF" if is_light else "#1E293B"),
            hover_color=t.get("btn_secondary_hover", "#F1F5F9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=80,
            height=32,
            font=("Segoe UI", 10.5, "bold")
        )

        # self.notification_btn removed from header per user request (Point 6 cross mark)
        # self.notification_btn.pack(side="right", padx=(0, 6))

        self._history_icon = self._load_ctk_icon("History.png", size=(15, 15)) or self._load_ctk_icon("Hisistory.png", size=(15, 15))
        self.leftover_btn = ctk.CTkButton(
            header_actions,
            text="History",
            image=self._history_icon,
            compound="left",
            command=self._open_history_tracker,
            fg_color=t.get("btn_secondary_bg", "#FFFFFF" if is_light else "#1E293B"),
            hover_color=t.get("btn_secondary_hover", "#F1F5F9" if is_light else "#334155"),
            text_color=t["text_main"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=88,
            height=32,
            font=("Segoe UI", 10.5, "bold")
        )
        self.leftover_btn.pack(side="right", padx=(0, 6))

        # 2. Top Control Strip (Drive Space, Local Orders, Open Dropbox)

        strip = ctk.CTkFrame(self, fg_color="transparent")

        self.strip = strip

        strip.pack(fill="x", padx=16, pady=(4, 6))

        if not hasattr(self, "path_var"):
            self.path_var = tk.StringVar(value=self.config_data.get("dropbox_path") or DEFAULT_DROPBOX_PATH)

        if not hasattr(self, "search_var"):
            self.search_var = tk.StringVar(value="")

        # Pill 1: Drive Space Gauge
        drive_card_bg = t["bg_card"]
        drive_card_border = t["border"]
        drive_card_fg = t["primary"] if is_light else t["secondary"]

        self.card_drive = ctk.CTkFrame(strip, fg_color=drive_card_bg, corner_radius=10, border_width=1, border_color=drive_card_border, height=36)
        self.card_drive.pack(side="left", padx=(0, 8), fill="y")

        self.drive_metric_lbl = ctk.CTkLabel(self.card_drive, text="Drive C: 146.5 GB / 365 GB (40% free)", text_color=drive_card_fg, font=("Segoe UI", 11, "bold"))
        self.drive_metric_lbl.pack(padx=14, pady=6)

        # Pill 2: Local Orders Badge
        self.card_local = ctk.CTkFrame(strip, fg_color=t["bg_card"], corner_radius=10, border_width=1, border_color=t["border"], height=36)
        self.card_local.pack(side="left", padx=(0, 8), fill="y")

        self.local_metric_lbl = ctk.CTkLabel(self.card_local, text="Local QC Orders: 0 (0 B on disk)", text_color=t["success"], font=("Segoe UI", 11, "bold"))
        self.local_metric_lbl.pack(side="left", padx=(12, 6), pady=4)

        self._refresh_local_icon = self._load_ctk_icon("Refresh-1.png", size=(15, 15))
        self.refresh_local_btn = ctk.CTkButton(
            self.card_local,
            text="" if self._refresh_local_icon else "↻",
            image=self._refresh_local_icon,
            command=self._scan_local_in_selected_vendors,
            fg_color="transparent",
            hover_color=t.get("btn_secondary_hover", "#F1F5F9" if is_light else "#253349"),
            text_color=t["text_muted"],
            width=28,
            height=28,
            corner_radius=6,
            font=("Segoe UI", 11)
        )
        self.refresh_local_btn.pack(side="right", padx=(0, 6), pady=4)

        # Mode Switcher: Dropbox Mode | FTP Auto-Download (Tista)
        saved_mode = self.config_data.get("app_mode", "Dropbox Mode")
        if saved_mode not in ("Dropbox Mode", "FTP Auto-Download"):
            saved_mode = "Dropbox Mode"
        self.app_mode_var = tk.StringVar(value=saved_mode)
        self.mode_switcher = ctk.CTkSegmentedButton(
            strip,
            values=["Dropbox Mode", "FTP Auto-Download"],
            variable=self.app_mode_var,
            command=self._switch_app_mode,
            font=("Segoe UI", 10, "bold"),
            selected_color=t["primary"],
            selected_hover_color=t["primary_hover"],
            height=34
        )
        self.mode_switcher.pack(side="left", padx=(4, 8))

        # Pill 4 (Right): Search Box moved to top control strip (Point 7 green marked area)
        search_border_col = t["border"]
        search_bg_col = t["bg_input"]

        self.search_box = ctk.CTkFrame(strip, fg_color=search_bg_col, corner_radius=10, border_width=1, border_color=search_border_col, height=36)
        self.search_box.pack(side="right", padx=(8, 0), fill="y")

        self._search_icon = self._load_ctk_icon("search.png", size=(14, 14))
        self.search_icon_lbl = ctk.CTkLabel(
            self.search_box,
            text="" if self._search_icon else "🔍",
            image=self._search_icon,
            text_color=t["text_muted"],
            font=("Segoe UI", 11)
        )
        self.search_icon_lbl.pack(side="left", padx=(10, 4))

        self.search_entry = ctk.CTkEntry(
            self.search_box,
            textvariable=self.search_var,
            placeholder_text="Search order, vendor...",
            fg_color="transparent",
            border_width=0,
            text_color=t["text_main"],
            font=("Segoe UI", 10.5),
            width=180,
            height=30
        )
        self.search_entry.pack(side="left", padx=(0, 2))
        self.search_entry.bind("<KeyRelease>", lambda e: self._filter_main_table())

        self.clear_search_btn = ctk.CTkButton(
            self.search_box,
            text="✕",
            command=self._clear_main_search,
            fg_color="transparent",
            hover_color=t.get("btn_secondary_hover", "#F1F5F9" if is_light else "#253349"),
            text_color=t["text_muted"],
            width=26,
            height=26,
            corner_radius=6,
            font=("Segoe UI", 10, "bold")
        )
        self.clear_search_btn.pack(side="left", padx=(0, 6))

        # 3. Bottom Status Var (Point 4: red mark removed, ticker bar hidden)
        self.status_var = tk.StringVar(value="")
        self.status_pill_lbl = None

        # 4. Main Body Split (Left Card + Right Card) - Expands to fill available middle area

        self.body_container = ctk.CTkFrame(self, fg_color="transparent")

        self.body_container.pack(side="top", fill="both", expand=True, padx=16, pady=(4, 16))

        # Left Card: Paste Order IDs Drawer

        self.card_left = ctk.CTkFrame(self.body_container, fg_color=t["bg_card"], corner_radius=14, border_width=1, border_color=t["border"], width=220)

        self.card_left.pack(side="left", fill="y", padx=(0, 8))

        self.card_left.pack_propagate(False)

        self.left_frame = self.card_left  # Alias for backward compatibility

        card_left_header = ctk.CTkFrame(self.card_left, fg_color="transparent")

        card_left_header.pack(fill="x", padx=8, pady=(8, 4))

        self.card_left_header = card_left_header

        self._toggle_bar_icon = self._load_ctk_icon("Toggle bar.png", size=(15, 15))
        self.btn_toggle_sidebar = ctk.CTkButton(

            card_left_header,

            text="" if self._toggle_bar_icon else "◨",

            image=self._toggle_bar_icon,

            command=self._toggle_drawer,

            fg_color="transparent",

            hover_color="#F1F5F9" if is_light else "#253349",

            text_color=t["text_main"],

            border_width=1,

            border_color=t["border"],

            corner_radius=8,

            width=26,

            height=26,

            font=("Segoe UI", 11, "bold")

        )

        self.btn_toggle_sidebar.pack(side="left", padx=(0, 4))

        self.btn_toggle_drawer = self.btn_toggle_sidebar  # Alias for backward compatibility
        self.btn_hide_left = self.btn_toggle_sidebar      # Alias for backward compatibility

        self.paste_title_lbl = ctk.CTkLabel(card_left_header, text="Paste Order IDs", font=("Segoe UI", 12, "bold"), text_color=t["text_main"])
        self.paste_title_lbl.pack(side="left")

        # Paste / Reset Dynamic Action Button in top header (Point 1: Paste text is Blue)
        self.paste_btn = ctk.CTkButton(
            card_left_header,
            text="Paste",
            command=self._paste_clipboard,
            fg_color=t.get("btn_secondary_bg", "#FFFFFF" if is_light else "#1E293B"),
            hover_color=t.get("btn_secondary_hover", "#F8FAFC" if is_light else "#334155"),
            text_color=t["primary"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=54,
            height=28,
            font=("Segoe UI", 10, "bold")
        )
        self.paste_btn.pack(side="right")
        self.clear_btn = self.paste_btn  # Alias for backward compatibility
        self.clear_top_btn = self.paste_btn  # Alias for backward compatibility

        # Row 2 (Green mark area): Unique Count on left + Clean Duplicate button on right
        row_sub = ctk.CTkFrame(self.card_left, fg_color="transparent")
        row_sub.pack(fill="x", padx=8, pady=(0, 6))
        self.row_sub = row_sub

        self.count_lbl = ctk.CTkLabel(row_sub, text="Unique: 0", font=("Segoe UI", 10.5, "bold"), text_color=t["text_muted"])
        self.count_lbl.pack(side="left", anchor="w")

        clean_btn_bg = t["success"] if getattr(self, "input_cleaned", False) else t.get("btn_disabled_bg", "#F1F5F9" if is_light else "#1E293B")
        clean_btn_fg = "#FFFFFF" if getattr(self, "input_cleaned", False) else t.get("btn_disabled_fg", "#94A3B8" if is_light else "#64748B")
        clean_btn_txt = "✔ Clean Duplicate" if getattr(self, "input_cleaned", False) else "🧹 Clean Duplicate"

        self.btn_clean_dedup = ctk.CTkButton(
            row_sub,
            text=clean_btn_txt,
            command=self._clean_and_deduplicate,
            state="disabled",  # Point 2: Inactive until data is pasted
            fg_color=clean_btn_bg,
            hover_color=t.get("btn_secondary_hover", "#E2E8F0" if is_light else "#334155"),
            text_color=clean_btn_fg,
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=118,
            height=28,
            font=("Segoe UI", 10, "bold")
        )
        self.btn_clean_dedup.pack(side="right")

        sync_state = "normal" if getattr(self, "input_cleaned", False) else "disabled"
        sync_btn_bg = t["primary"] if getattr(self, "input_cleaned", False) else t.get("btn_disabled_bg", "#CBD5E1" if is_light else "#334155")
        sync_btn_fg = ("#FFFFFF" if is_light else "#0B1120") if getattr(self, "input_cleaned", False) else t.get("btn_disabled_fg", "#94A3B8" if is_light else "#64748B")

        self.btn_add_to_sync = ctk.CTkButton(
            self.card_left,
            text="+ Add to sync list",
            state=sync_state,
            command=self._add_to_sync_list,
            fg_color=sync_btn_bg,
            hover_color=t["primary_hover"],
            text_color=sync_btn_fg,
            corner_radius=8,
            height=34,
            font=("Segoe UI", 11, "bold")
        )
        self.btn_add_to_sync.pack(side="bottom", fill="x", padx=8, pady=(0, 8))

        self.input_text = ctk.CTkTextbox(

            self.card_left,

            fg_color=t["bg_input"],

            text_color=t["text_main"],

            corner_radius=8,

            border_width=1,

            border_color=t["border"],

            font=("Consolas", 11)

        )

        self.input_text.bind("<KeyRelease>", self._on_input_text_changed)
        self.input_text.bind("<<Paste>>", lambda e: self.after(10, self._on_input_text_changed))
        self.input_text.bind("<ButtonRelease>", lambda e: self.after(10, self._on_input_text_changed))

        # Textbox fills the remaining space in the middle
        self.input_text.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        # Right Card: Sync List Dashboard Table

        self.card_right = ctk.CTkFrame(self.body_container, fg_color=t["bg_card"], corner_radius=14, border_width=1, border_color=t["border"])

        self.card_right.pack(side="left", fill="both", expand=True)

        self.right_frame = self.card_right  # Alias

        card_right_header = ctk.CTkFrame(self.card_right, fg_color="transparent")
        self.card_right_header = card_right_header
        card_right_header.pack(fill="x", padx=14, pady=(10, 8))

        # Action Buttons moved up into card_right_header (Point 7 green marked area)
        self.btn_make_local_all = ctk.CTkButton(
            card_right_header,
            text="Make Local (Ready for QC)",
            command=self._make_all_local,
            fg_color=t["action_btn_make_local_bg"],
            hover_color=t["primary_hover"],
            text_color=t["action_btn_make_local_fg"],
            corner_radius=8,
            height=34,
            width=185,
            font=("Segoe UI", 11, "bold")
        )
        self.btn_make_local_all.pack(side="left", padx=(0, 8))

        self.btn_make_online_all = ctk.CTkButton(
            card_right_header,
            text="Free Up Space (Make Online-Only)",
            command=self._make_all_online,
            fg_color=t["action_btn_free_space_bg"],
            hover_color=t["secondary_hover"],
            text_color=t["action_btn_free_space_fg"],
            corner_radius=8,
            height=34,
            width=235,
            font=("Segoe UI", 11, "bold")
        )
        self.btn_make_online_all.pack(side="left")

        # Header action buttons on right card (wrapped in dedicated container to prevent squishing)

        header_actions_right = ctk.CTkFrame(card_right_header, fg_color="transparent")

        header_actions_right.pack(side="right")

        # Point 7: "Clear Dash" moves to "Local Scan" position (top right outer, tight icon gap)
        self._clean_dash_icon = self._load_ctk_icon("Clean Dash.png", size=(15, 15))
        self.btn_clean_dashboard = ctk.CTkButton(
            header_actions_right,
            text="Clean Dash",
            image=self._clean_dash_icon,
            compound="left",
            command=self._clean_dashboard,
            fg_color=t.get("btn_secondary_bg", "#FFFFFF" if is_light else "#1E293B"),
            hover_color="#FEE2E2" if is_light else "#334155",
            text_color=t.get("danger_inline", t["danger"]) if is_light else t["danger"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            height=34,
            font=("Segoe UI", 10.5, "bold")
        )
        self.btn_clean_dashboard.pack(side="right", padx=(6, 0))

        # Point 7: "Local Scan" moves to "Remove" position (top right inner)
        self._scan_local_icon = self._load_ctk_icon("Scan.png", size=(15, 15))
        self.btn_scan_local = ctk.CTkButton(
            header_actions_right,
            text="Scan Local",
            image=self._scan_local_icon,
            compound="left",
            command=self._scan_local_in_selected_vendors,
            fg_color=t.get("btn_secondary_bg", "#FFFFFF" if is_light else "#1E293B"),
            hover_color=t.get("btn_secondary_hover", "#F8FAFC" if is_light else "#334155"),
            text_color=t["primary"] if is_light else t["secondary"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            height=34,
            font=("Segoe UI", 10.5, "bold")
        )
        self.btn_scan_local.pack(side="right", padx=(6, 0))

        # Table Footer Bar inside card_right (Pinned to bottom of card_right first so it is never clipped!)
        self.table_footer = ctk.CTkFrame(self.card_right, fg_color="transparent")
        self.table_footer.pack(side="bottom", fill="x", padx=14, pady=(2, 8))

        footer_row = ctk.CTkFrame(self.table_footer, fg_color="transparent")
        self.footer_row = footer_row
        footer_row.pack(fill="x")

        footer_left = ctk.CTkFrame(footer_row, fg_color="transparent")
        footer_left.pack(side="left", fill="x", expand=True)

        footer_meta_row = ctk.CTkFrame(footer_left, fg_color="transparent")
        footer_meta_row.pack(fill="x", pady=(0, 3))

        self.total_lbl = ctk.CTkLabel(
            footer_meta_row,
            text="Total Orders in Dashboard: 0",
            font=("Segoe UI", 10.5, "bold"),
            text_color=t["text_main"]
        )
        self.total_lbl.pack(side="left", anchor="w")

        # Real-time Download Speed & ETA in green box area right next to total_lbl (Point 5)
        self.speed_eta_lbl = ctk.CTkLabel(
            footer_meta_row,
            text="",
            font=("Segoe UI", 10.5, "bold"),
            text_color=t["primary"]
        )
        self.speed_eta_lbl.pack(side="left", padx=(18, 0), anchor="w")

        # Subtle non-blocking status pill for instant user feedback
        self.status_pill_lbl = ctk.CTkLabel(
            footer_meta_row,
            textvariable=self.status_var,
            font=("Segoe UI", 9.5),
            text_color=t["text_muted"]
        )
        self.status_pill_lbl.pack(side="left", padx=(14, 0), anchor="w")

        self.total_progress = ctk.CTkProgressBar(
            footer_left,
            fg_color="#DCE9F5" if is_light else "#253349",
            progress_color=t["primary"],
            corner_radius=6,
            height=10
        )
        self.total_progress.set(0.0)
        self.total_progress.pack(fill="x")

        # Point 7 & Point 2: "Remove" in table footer, same size as Pause & Stop (width=84, height=30, tight icon gap)
        self._remove_icon = self._load_ctk_icon("Remove.png", size=(15, 15))
        self.btn_remove_selected = ctk.CTkButton(
            footer_row,
            text="Remove",
            image=self._remove_icon,
            compound="left",
            command=self._remove_selected_from_dashboard,
            fg_color=t["bg_card"],
            hover_color="#FEE2E2" if is_light else "#7F1D1D",
            text_color=t.get("danger_inline", t["danger"]) if is_light else t["danger"],
            border_width=1,
            border_color=t["border"],
            corner_radius=8,
            width=94,
            height=32,
            font=("Segoe UI", 10.5, "bold")
        )
        self.btn_remove_selected.pack(side="right", padx=(6, 0), anchor="center")

        # Stop button moved to table footer (Point 7 green box 2)
        self.btn_stop = ctk.CTkButton(
            footer_row,
            text="⏹ Stop",
            command=self._request_stop,
            fg_color=t["action_btn_stop_bg"],
            hover_color=t["danger_hover"],
            text_color=t["action_btn_stop_fg"],
            corner_radius=8,
            width=88,
            height=32,
            font=("Segoe UI", 10.5, "bold")
        )
        self.btn_stop.pack(side="right", padx=(6, 0), anchor="center")

        # Pause button moved to table footer (Point 7 green box 1)
        self.btn_pause = ctk.CTkButton(
            footer_row,
            text="⏸ Pause",
            command=self._toggle_pause,
            fg_color=t["action_btn_pause_bg"],
            hover_color=t["accent_hover"],
            text_color=t["action_btn_pause_fg"],
            corner_radius=8,
            width=88,
            height=32,
            font=("Segoe UI", 10.5, "bold")
        )
        self.btn_pause.pack(side="right", padx=(6, 0), anchor="center")

        self.single_lbl = None
        self.single_progress = None

        # Table using styled ttk.Treeview inside card_right (Expands in middle)
        tree_frame = ctk.CTkFrame(self.card_right, fg_color="transparent")

        tree_frame.pack(side="top", fill="both", expand=True, padx=14, pady=(0, 4))

        # Point 3 & 5: Status before Files; dedicated Original (FTP) and 2 Completed columns (Explorer + Photoshop)
        columns = ("order_id", "vendor", "status", "files", "size", "make_local", "make_online", "original", "completed", "completed_ps")

        self.tree = ttk.Treeview(tree_frame, columns=columns, show="tree headings", selectmode="extended", style="Custom.Treeview")

        # Column #0 is dedicated purely to Checkbox (Centered, separate column)
        self.tree.heading("#0", text="", image=self.chk_master_unchecked_img, anchor="center", command=self._toggle_master_checkbox)

        self.tree.heading("order_id", text="Order ID ˅", anchor="w")

        self.tree.heading("vendor", text="Vendor", image="", anchor="w")

        self.tree.heading("status", text="Status", anchor="w")

        self.tree.heading("files", text="Files (0)", anchor="w")

        self.tree.heading("size", text="File Size (0 B)", anchor="w")

        self.tree.heading("make_local", text="Download", anchor="w")

        self.tree.heading("make_online", text="Transfer", anchor="w")

        self.tree.heading("original", text="Original", anchor="w")

        self.tree.heading("completed", text="Completed", anchor="w")

        self.tree.heading("completed_ps", text="Open In", anchor="w")

        self.tree.column("#0", width=34, minwidth=34, stretch=False, anchor="center")

        self.tree.column("order_id", width=86, minwidth=74, stretch=True, anchor="w")

        self.tree.column("vendor", width=110, minwidth=85, stretch=True, anchor="w")

        self.tree.column("status", width=84, minwidth=70, stretch=True, anchor="w")

        self.tree.column("files", width=74, minwidth=64, stretch=True, anchor="w")

        self.tree.column("size", width=155, minwidth=130, stretch=True, anchor="w")

        self.tree.column("make_local", width=66, minwidth=54, stretch=True, anchor="w")

        self.tree.column("make_online", width=68, minwidth=54, stretch=True, anchor="w")

        self.tree.column("original", width=82, minwidth=68, stretch=True, anchor="w")

        self.tree.column("completed", width=78, minwidth=68, stretch=True, anchor="w")

        self.tree.column("completed_ps", width=60, minwidth=52, stretch=True, anchor="w")

        # Status Tags configuration

        self.tree.tag_configure("row_local", background=t["status_local_bg"], foreground=t["status_local_fg"])

        self.tree.tag_configure("row_syncing", background=t["status_sync_bg"], foreground=t["status_sync_fg"])

        self.tree.tag_configure("row_online", background=t["status_cloud_bg"], foreground=t["status_cloud_fg"])

        self.tree.tag_configure("row_notfound", background=t["status_notfound_bg"], foreground=t["status_notfound_fg"])

        self.tree.tag_configure("row_ftp", background=t.get("status_ftp_bg", "#FFFFFF"), foreground=t.get("status_ftp_fg", "#1F1D2F"))

        # Multi-vendor sequential tags: first vendor #FFFFFF, subsequent vendors #FCFDF4
        self.tree.tag_configure("row_v0", background="#FFFFFF" if is_light else t["bg_card"], foreground="#1F1D2F" if is_light else t["text_main"])
        self.tree.tag_configure("row_v1", background="#FCFDF4" if is_light else t["bg_card"], foreground="#1F1D2F" if is_light else t["text_main"])

        # Text selection overlay state for Order ID column & Action cell overlays (Point 1 & Point 7)
        self._selected_order_ids = []
        self._order_id_overlays = {}
        self._action_cell_overlays = {}

        # Scrollbar
        self._tree_scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self._on_tree_yview)
        self.tree.configure(yscrollcommand=lambda *args: (self._tree_scroll.set(*args), self._update_all_tree_overlays()))
        self.tree.pack(side="left", fill="both", expand=True)
        self._tree_scroll.pack(side="right", fill="y")
        self.tree.bind("<MouseWheel>", lambda e: self.after_idle(self._update_all_tree_overlays), add="+")
        self.tree.bind("<Configure>", lambda e: self.after_idle(self._update_all_tree_overlays), add="+")
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.after_idle(self._update_action_cell_overlays), add="+")
        self.after(60, self._update_column_group_headers)

        # Tree Bindings

        self.tree.bind("<Button-1>", self._on_tree_click)
        self.tree.bind("<Motion>", self._on_tree_motion)
        self.tree.bind("<Leave>", self._on_tree_leave)
        self.tree.bind("<B1-Motion>", self._on_tree_drag_motion)
        self.tree.bind("<ButtonRelease-1>", self._on_tree_drag_release)

        self.tree.bind("<Double-1>", self._on_tree_double_click)

        self.tree.bind("<Button-3>", self._on_tree_right_click)

        # Shortcut Bindings (Ctrl+C for order ID copying, Ctrl+F for search focus)
        self.tree.bind("<Control-c>", self._on_global_copy)
        self.tree.bind("<Control-C>", self._on_global_copy)
        self.bind("<Control-c>", self._on_global_copy)
        self.bind("<Control-C>", self._on_global_copy)

        self.tree.bind("<Control-f>", self._activate_search)
        self.tree.bind("<Control-F>", self._activate_search)
        self.bind("<Control-f>", self._activate_search)
        self.bind("<Control-F>", self._activate_search)

        self.tree.bind("<Delete>", self._remove_selected_from_dashboard)

        self.tree.bind("<BackSpace>", self._remove_selected_from_dashboard)

        self.tree.bind("<space>", self._on_space_key)

        # Context menu

        self.context_menu = tk.Menu(self, tearoff=0, bg=t["bg_card"], fg=t["text_main"], activebackground=t["primary"], activeforeground="white")

        self.context_menu.add_command(label="📋 Copy Order ID(s) (Ctrl+C)", command=self._copy_selected_order_ids)

        self.context_menu.add_command(label="📂 Open in File Explorer", command=self._open_selected_folder)

        self.context_menu.add_separator()

        self.context_menu.add_command(label="📥 Make Local (Download)", command=self._make_selected_local)

        self.context_menu.add_command(label="☁ Make Cloud (Free Space)", command=self._make_selected_online)

        self.context_menu.add_separator()

        self.context_menu.add_command(label="🔍 Review / Filter Files", command=self._open_order_review)

        self.context_menu.add_command(label="🗑️ Remove Selected from List (Del)", command=self._remove_selected_from_dashboard)

    def _toggle_theme(self):

        """Switches dynamically between Dark and Light mode following Picture Style."""

        self.theme_name = "dark" if self.theme_name == "light" else "light"

        self.config_data["theme"] = self.theme_name

        save_config(self.config_data)

        ctk.set_appearance_mode(self.theme_name)

        self.theme = BRAND_THEMES[self.theme_name]

        self._rebuild_ui()

    def _rebuild_ui(self):

        """Re-renders UI widgets in the newly selected theme while seamlessly preserving active state."""

        raw_text = self.input_text.get("1.0", "end-1c") if hasattr(self, "input_text") else ""

        cleaned = getattr(self, "input_cleaned", False)

        drawer_was_open = getattr(self, "drawer_open", True)

        search_val = self.search_var.get() if hasattr(self, "search_var") else ""

        existing_items = dict(self.table_items) if hasattr(self, "table_items") else {}

        existing_cb = dict(self.order_checkboxes) if hasattr(self, "order_checkboxes") else {}

        # Clear existing widgets

        for child in self.winfo_children():

            if isinstance(child, (tk.Toplevel, ctk.CTkToplevel)):

                continue

            try:

                child.destroy()

            except Exception:

                pass

        # Re-initialize style and widgets with new theme tokens

        self._setup_style()

        self._create_widgets()

        # Restore input state

        if hasattr(self, "input_text"):

            self.input_text.delete("1.0", "end")

            self.input_text.insert("1.0", raw_text)

            self._update_order_count()

        if cleaned:

            self.input_cleaned = True

            t = self.theme

            self.btn_clean_dedup.configure(

                text="✔ Clean Duplicate",

                fg_color=t["success"],

                hover_color=t["success_hover"],

                text_color="#FFFFFF"

            )

            sync_fg = "white" if self.theme_name == "light" else "#0b1120"

            self.btn_add_to_sync.configure(

                state="normal",

                fg_color=t["primary"],

                hover_color=t["primary_hover"],

                text_color=sync_fg

            )

        if not drawer_was_open:

            self._collapse_drawer()

        # Restore table items

        self._create_checkbox_icons()

        m_img = self.chk_master_checked_img if getattr(self, "master_checked", False) else self.chk_master_unchecked_img

        self.tree.heading("#0", text="", image=m_img, anchor="center")
        self.tree.heading("order_id", text="Order ID ˅", anchor="w")

        for iid, data in existing_items.items():

            vals = data.get("values", ()) if isinstance(data, dict) else tuple(data)

            tag = data.get("tag", "row_online") if isinstance(data, dict) else "row_online"

            chk = existing_cb.get(iid, "☐")

            chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img

            self.tree.insert("", "end", iid=iid, text="", image=chk_img, values=vals, tags=(tag,))

        self.table_items = existing_items

        self.order_checkboxes = existing_cb

        # Restore metrics & badges

        self._update_vendor_btn_label()

        self._update_storage_metrics()

        self._update_leftover_badge()

        self._update_notification_badge()

        tot_cnt = len(self.table_items)

        loc_cnt = sum(1 for v in self.table_items.values() if any("local" in str(x).lower() for x in (v if isinstance(v, (list, tuple)) else [])))

        if hasattr(self, "total_lbl") and self.total_lbl:

            if tot_cnt > 0 and loc_cnt > 0:

                self.total_lbl.configure(text=f"Total Orders in Dashboard: {tot_cnt} ({loc_cnt} Local, {tot_cnt - loc_cnt} Cloud)")

            else:

                self.total_lbl.configure(text=f"Total Orders in Dashboard: {tot_cnt}")

        if hasattr(self, "total_progress") and self.total_progress:

            self.total_progress.set(loc_cnt / max(tot_cnt, 1) if tot_cnt > 0 else 0.0)

    def _collapse_drawer(self):
        self.drawer_open = False
        if hasattr(self, "paste_title_lbl") and self.paste_title_lbl.winfo_exists():
            self.paste_title_lbl.pack_forget()
        if hasattr(self, "paste_btn") and self.paste_btn.winfo_exists():
            self.paste_btn.pack_forget()
        if hasattr(self, "clear_top_btn") and self.clear_top_btn.winfo_exists():
            self.clear_top_btn.pack_forget()
        if hasattr(self, "row_sub") and self.row_sub.winfo_exists():
            self.row_sub.pack_forget()
        if hasattr(self, "count_lbl") and self.count_lbl.winfo_exists():
            self.count_lbl.pack_forget()
        if hasattr(self, "btn_clean_dedup") and self.btn_clean_dedup.winfo_exists():
            self.btn_clean_dedup.pack_forget()
        if hasattr(self, "input_text") and self.input_text.winfo_exists():
            self.input_text.pack_forget()
        if hasattr(self, "btn_add_to_sync") and self.btn_add_to_sync.winfo_exists():
            self.btn_add_to_sync.pack_forget()

        self.card_left.configure(width=46)
        if hasattr(self, "btn_toggle_sidebar") and self.btn_toggle_sidebar.winfo_exists():
            if not getattr(self, "_toggle_bar_icon", None):
                self.btn_toggle_sidebar.configure(text="▶")
            self.btn_toggle_sidebar.pack_configure(padx=0)
        self.status_var.set("Order IDs sidebar collapsed.")

    def _expand_drawer(self):
        self.drawer_open = True
        self.card_left.configure(width=220)
        if hasattr(self, "btn_toggle_sidebar") and self.btn_toggle_sidebar.winfo_exists():
            if not getattr(self, "_toggle_bar_icon", None):
                self.btn_toggle_sidebar.configure(text="◨")
            self.btn_toggle_sidebar.pack_configure(padx=(0, 4))
        if hasattr(self, "paste_title_lbl") and self.paste_title_lbl.winfo_exists():
            self.paste_title_lbl.pack(side="left")
        if hasattr(self, "paste_btn") and self.paste_btn.winfo_exists():
            self.paste_btn.pack(side="right")
        if hasattr(self, "row_sub") and self.row_sub.winfo_exists():
            self.row_sub.pack(fill="x", padx=8, pady=(0, 6))
        if hasattr(self, "count_lbl") and self.count_lbl.winfo_exists():
            self.count_lbl.pack(side="left", anchor="w")
        if hasattr(self, "btn_clean_dedup") and self.btn_clean_dedup.winfo_exists():
            self.btn_clean_dedup.pack(side="right")
        if hasattr(self, "btn_add_to_sync") and self.btn_add_to_sync.winfo_exists():
            self.btn_add_to_sync.pack(side="bottom", fill="x", padx=8, pady=(0, 8))
        if hasattr(self, "input_text") and self.input_text.winfo_exists():
            self.input_text.pack(fill="both", expand=True, padx=8, pady=(0, 6))
        self.status_var.set("Order IDs sidebar expanded.")

    def _toggle_drawer(self):
        """Toggles the Paste Order IDs left drawer between collapsed and visible."""
        if getattr(self, "drawer_open", True):
            self._collapse_drawer()
        else:
            self._expand_drawer()

    def show_toast(self, message, duration_ms=4000):
        """Displays a non-blocking temporary status notification in the footer."""
        self.status_var.set(message)
        if duration_ms > 0:
            def _clear():
                if self.status_var.get() == message:
                    self.status_var.set("")
            self.after(duration_ms, _clear)

    def _on_input_text_changed(self, event=None):

        self._update_order_count()

        self.input_cleaned = False

        has_content = bool(self.input_text.get("1.0", "end-1c").strip())
        t = self.theme
        is_light = (self.theme_name == "light")

        if hasattr(self, "paste_btn") and self.paste_btn.winfo_exists():
            if has_content:
                # Point 3: When Reset button appears, its text color is RED
                self.paste_btn.configure(
                    text="Reset",
                    command=self._clear_input,
                    text_color=t["danger"],
                    hover_color="#FEE2E2" if is_light else "#7F1D1D"
                )
            else:
                self.paste_btn.configure(
                    text="Paste",
                    command=self._paste_clipboard,
                    text_color=t["primary"],
                    hover_color="#F8FAFC" if is_light else "#334155"
                )

        if hasattr(self, "btn_clean_dedup") and self.btn_clean_dedup.winfo_exists():
            if has_content:
                # Point 2: Active when data is pasted
                self.btn_clean_dedup.configure(
                    state="normal",
                    text="🧹 Clean Duplicate",
                    fg_color=t.get("btn_secondary_bg", "#FFFFFF" if is_light else "#1E293B"),
                    hover_color=t.get("btn_secondary_hover", "#F8FAFC" if is_light else "#334155"),
                    text_color=t["text_main"],
                    border_color=t["border"]
                )
            else:
                # Point 2: Inactive until data is pasted
                self.btn_clean_dedup.configure(
                    state="disabled",
                    text="🧹 Clean Duplicate",
                    fg_color=t.get("btn_disabled_bg", "#F1F5F9" if is_light else "#1E293B"),
                    hover_color=t.get("btn_disabled_bg", "#F1F5F9" if is_light else "#1E293B"),
                    text_color=t.get("btn_disabled_fg", "#94A3B8" if is_light else "#64748B"),
                    border_color=t["border"]
                )

        if hasattr(self, "btn_add_to_sync") and self.btn_add_to_sync.winfo_exists():
            self.btn_add_to_sync.configure(
                state="disabled",
                fg_color=t.get("btn_disabled_bg", "#CBD5E1" if is_light else "#334155"),
                text_color=t.get("btn_disabled_fg", "#94A3B8" if is_light else "#64748B")
            )

    def _clean_and_deduplicate(self):

        raw = self.input_text.get("1.0", "end-1c")

        if not raw.strip():

            messagebox.showinfo("Empty Input", "Please enter or paste Order IDs first.", parent=self)

            return

        orders, invalid = self._parse_order_ids()

        if not orders:

            messagebox.showwarning("No Valid Orders", "No valid Order IDs found in the input.", parent=self)

            return

        seen = set()

        unique_orders = []

        for o in orders:

            if o not in seen:

                seen.add(o)

                unique_orders.append(o)

        formatted = "\n".join(f"#{o}" for o in unique_orders)

        self.input_text.delete("1.0", "end")

        self.input_text.insert("1.0", formatted)

        self.input_cleaned = True

        self._update_order_count()

        t = self.theme

        self.btn_clean_dedup.configure(

            text="✔ Clean Duplicate",

            fg_color=t["success"],

            hover_color=t["success_hover"],

            text_color="#FFFFFF"

        )

        self.btn_add_to_sync.configure(

            state="normal",

            fg_color=t["primary"],

            hover_color=t["primary_hover"],

            text_color="#FFFFFF"

        )

        if hasattr(self, "paste_btn") and self.paste_btn.winfo_exists():
            self.paste_btn.configure(
                text="Reset",
                command=self._clear_input,
                text_color=t["danger"],
                hover_color="#FEE2E2" if (self.theme_name == "light") else "#7F1D1D"
            )

        self.status_var.set(f"Cleaned duplicates: {len(unique_orders)} unique orders ready.")

    def _clean_dashboard(self):

        if self.is_running:

            messagebox.showwarning("Busy", "Cannot clean dashboard while a process is running.", parent=self)

            return

        if not self.tree.get_children():

            messagebox.showinfo("Dashboard Empty", "Sync List Dashboard is already empty.", parent=self)

            return

        ans = messagebox.askyesno(

            "Clean Dashboard",

            "Are you sure you want to clear all orders and information from the Sync List Dashboard?",

            parent=self

        )

        if ans:

            self.tree.delete(*self.tree.get_children())

            self.resolved_orders.clear()

            self.table_items.clear()

            self.order_checkboxes.clear()

            self.order_file_whitelists.clear()

            if hasattr(self, "total_progress") and self.total_progress:

                self.total_progress.set(0.0)

            if hasattr(self, "total_lbl") and self.total_lbl:

                self.total_lbl.configure(text="Total Orders in Dashboard: 0")

            if hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl:
                self.speed_eta_lbl.configure(text="")

            self._clear_order_id_highlights()
            self._clear_action_cell_overlays()
            self._update_table_header_metrics()

            self.status_var.set("Dashboard cleared.")

    def _toggle_master_checkbox(self):

        all_iids = self.tree.get_children()

        if not all_iids:

            return

        self.master_checked = not getattr(self, "master_checked", False)

        new_mark = "☑" if self.master_checked else "☐"

        m_img = self.chk_master_checked_img if self.master_checked else self.chk_master_unchecked_img

        row_img = self.chk_checked_img if self.master_checked else self.chk_unchecked_img

        self.tree.heading("#0", text="", image=m_img, anchor="center")

        for iid in all_iids:

            self.order_checkboxes[iid] = new_mark

            self.tree.item(iid, image=row_img)

        self.status_var.set(f"{'Selected' if self.master_checked else 'Deselected'} all {len(all_iids)} orders.")

    def _toggle_row_checkbox(self, item_id):

        cur = self.order_checkboxes.get(item_id, "☐")

        new_val = "☑" if cur == "☐" else "☐"

        self.order_checkboxes[item_id] = new_val

        new_img = self.chk_checked_img if new_val == "☑" else self.chk_unchecked_img

        self.tree.item(item_id, image=new_img)

        all_iids = self.tree.get_children()

        self._update_master_checkbox_state()

    def _update_master_checkbox_state(self):
        all_iids = self.tree.get_children()
        if all_iids:
            all_checked = all(self.order_checkboxes.get(i, "☐") == "☑" for i in all_iids)
            self.master_checked = all_checked
            m_img = self.chk_master_checked_img if all_checked else self.chk_master_unchecked_img
            self.tree.heading("#0", text="", image=m_img, anchor="center")

    def _activate_search(self, event=None):
        """Focuses the search box when Ctrl+F is pressed (Point 5)."""
        if hasattr(self, "search_entry") and self.search_entry.winfo_exists():
            self.search_entry.focus_set()
            try:
                if hasattr(self.search_entry, "_entry"):
                    self.search_entry._entry.focus_set()
                    self.search_entry._entry.select_range(0, "end")
                    self.search_entry._entry.icursor("end")
                else:
                    self.search_entry.select_range(0, "end")
            except Exception:
                pass
            self.status_var.set("🔍 Search active. Type to filter orders...")
            return "break"

    def _on_global_copy(self, event=None):
        """Global Ctrl+C copy handler: respects entry/text widgets, otherwise copies selected order IDs."""
        focused = self.focus_get()
        if focused and isinstance(focused, (tk.Entry, tk.Text)):
            try:
                if focused.selection_get():
                    return  # Native copy handles it
            except Exception:
                pass
        self._copy_selected_order_ids(event)
        return "break"

    def _highlight_order_id_rows(self, row_ids):
        """Highlights only the Order ID text in the Order ID column like selected text (Point 1)."""
        self._selected_order_ids = list(row_ids)
        if hasattr(self, "tree") and self.tree.winfo_exists():
            self.tree.selection_set(row_ids)
        self._update_order_id_overlay_positions()

    def _clear_order_id_highlights(self):
        """Removes the visual text selection overlays and clears selection."""
        self._selected_order_ids = []
        if hasattr(self, "_order_id_overlays"):
            for lbl in self._order_id_overlays.values():
                try:
                    lbl.place_forget()
                except Exception:
                    pass
        if hasattr(self, "tree") and self.tree.winfo_exists():
            self.tree.selection_set([])

    def _highlight_tree_rows(self, row_ids):
        return self._highlight_order_id_rows(row_ids)

    def _clear_tree_highlights(self):
        return self._clear_order_id_highlights()

    def _update_order_id_overlay_positions(self, *args):
        """Repositions text-selection overlay labels over Order ID text cells."""
        if not hasattr(self, "tree") or not self.tree.winfo_exists():
            return
        if not hasattr(self, "_order_id_overlays"):
            self._order_id_overlays = {}
        active_set = set(getattr(self, "_selected_order_ids", []))

        # Hide overlays no longer selected
        for iid, lbl in list(self._order_id_overlays.items()):
            if iid not in active_set:
                try:
                    lbl.place_forget()
                except Exception:
                    pass

        if not active_set:
            return

        t = getattr(self, "theme", BRAND_THEMES.get(getattr(self, "theme_name", "light"), BRAND_THEMES["light"]))
        is_light = (getattr(self, "theme_name", "light") == "light")
        hl_bg = t.get("primary", "#292194") if is_light else t.get("tree_select", "#222d52")
        hl_fg = "#FFFFFF" if is_light else t.get("tree_select_fg", "#7bb5ef")

        font = tkFont.Font(family="Segoe UI", size=10)
        for iid in getattr(self, "_selected_order_ids", []):
            try:
                box = self.tree.bbox(iid, "order_id") or self.tree.bbox(iid, "#1")
                if not box:
                    if iid in self._order_id_overlays:
                        self._order_id_overlays[iid].place_forget()
                    continue
                x, y, w, h = box
                vals = self.tree.item(iid, "values")
                raw_text = str(vals[0]) if vals and len(vals) > 0 else ""
                if not raw_text:
                    continue
                text_w = font.measure(raw_text) + 8
                if iid not in self._order_id_overlays or not self._order_id_overlays[iid].winfo_exists():
                    lbl = tk.Label(
                        self.tree,
                        bg=hl_bg,
                        fg=hl_fg,
                        font=font,
                        anchor="center",
                        cursor="xterm"
                    )
                    lbl.bind("<Button-1>", lambda e, l=lbl: self._on_overlay_lbl_click(e, l))
                    lbl.bind("<B1-Motion>", lambda e, l=lbl: self._on_overlay_lbl_motion(e, l))
                    lbl.bind("<ButtonRelease-1>", lambda e, l=lbl: self._on_overlay_lbl_release(e, l))
                    self._order_id_overlays[iid] = lbl
                lbl = self._order_id_overlays[iid]
                lbl.configure(text=raw_text, bg=hl_bg, fg=hl_fg)
                lbl.place(x=x + 4, y=y + 1, width=text_w, height=max(h - 2, 12))
            except Exception:
                pass

    def _on_overlay_lbl_click(self, event, lbl):
        event.x += lbl.winfo_x()
        event.y += lbl.winfo_y()
        return self._on_tree_click(event)

    def _on_overlay_lbl_motion(self, event, lbl):
        event.x += lbl.winfo_x()
        event.y += lbl.winfo_y()
        return self._on_tree_drag_motion(event)

    def _on_overlay_lbl_release(self, event, lbl):
        event.x += lbl.winfo_x()
        event.y += lbl.winfo_y()
        return self._on_tree_drag_release(event)

    def _on_local_cell_click(self, item_id):
        if not hasattr(self, "tree") or not self.tree.exists(item_id):
            return
        vals = self.tree.item(item_id, "values")
        btn_text = str(vals[5]).strip() if vals and len(vals) > 5 else ""
        if "local" in btn_text.lower() or "syncing" in btn_text.lower():
            self._make_single_order_local(item_id)
        else:
            self.tree.selection_set(item_id)

    def _on_ps_cell_click(self, item_id):
        if not hasattr(self, "tree") or not self.tree.exists(item_id):
            return
        vals = self.tree.item(item_id, "values")
        val_ps = str(vals[9]).strip() if vals and len(vals) > 9 else "-"
        status_lower = str(vals[2]).strip().lower() if vals and len(vals) > 2 else ""
        if val_ps not in ("-", "[ - ]", "") and "local" in status_lower:
            self.tree.selection_set(item_id)
            self._open_order_in_photoshop(item_id)
        else:
            self.tree.selection_set(item_id)
            if val_ps not in ("-", "[ - ]", ""):
                self.status_var.set("ℹ️ Make order Local first to open directly in Photoshop.")

    def _on_cloud_cell_click(self, item_id):
        if not hasattr(self, "tree") or not self.tree.exists(item_id):
            return
        vals = self.tree.item(item_id, "values")
        btn_text = str(vals[6]).strip() if vals and len(vals) > 6 else ""
        if "online" in btn_text.lower() or "cloud" in btn_text.lower() or "offloading" in btn_text.lower():
            self._make_single_order_online(item_id)
        else:
            self.tree.selection_set(item_id)

    def _load_ctk_icon(self, filename, size=(16, 16)):
        """Loads and caches a CTkImage from Icon/<filename> with graceful fallback."""
        cache = getattr(self, "_ctk_icon_cache", None)
        if cache is None:
            cache = {}
            self._ctk_icon_cache = cache
        key = (filename, size)
        if key in cache:
            return cache[key]
        try:
            icon_path = os.path.join(get_icon_dir(), filename)
            if os.path.isfile(icon_path):
                resample = Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS
                img = Image.open(icon_path).convert("RGBA").resize(size, resample)
                ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=size)
                cache[key] = ctk_img
                return ctk_img
        except Exception:
            pass
        cache[key] = None
        return None

    def _get_folder_gif_frames(self, key, filenames, size=(18, 18)):
        """Loads and caches animated GIF (or static image) frames for Original/Completed folder icons."""
        cache = getattr(self, "_folder_gif_cache", None)
        if cache is None:
            cache = {}
            self._folder_gif_cache = cache
        if key in cache:
            return cache[key]
        frames = []
        resample = Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS
        icon_dir = get_icon_dir()
        for fname in filenames:
            fpath = os.path.join(icon_dir, fname)
            if not os.path.isfile(fpath):
                continue
            try:
                if fname.lower().endswith(".gif"):
                    from PIL import ImageSequence
                    im = Image.open(fpath)
                    for fr in ImageSequence.Iterator(im):
                        rgba = fr.convert("RGBA").resize(size, resample)
                        frames.append(ImageTk.PhotoImage(rgba))
                else:
                    im = Image.open(fpath).convert("RGBA").resize(size, resample)
                    frames.append(ImageTk.PhotoImage(im))
                if frames:
                    break
            except Exception:
                frames = []
        if not frames:
            try:
                img = Image.new("RGBA", size, (0, 0, 0, 0))
                draw = ImageDraw.Draw(img)
                draw.polygon([(1, 4), (7, 4), (9, 6), (16, 6), (16, 15), (1, 15)], fill="#f6ce4c", outline="#b45309")
                draw.line([(2, 7), (15, 7)], fill="#fde68a", width=1)
                frames.append(ImageTk.PhotoImage(img))
            except Exception:
                pass
        cache[key] = frames
        if not hasattr(self, "_folder_gif_idx"):
            self._folder_gif_idx = {}
        self._folder_gif_idx[key] = 0
        if len(frames) > 1 and not getattr(self, "_explorer_gif_animating", False):
            self._explorer_gif_animating = True
            self.after(70, self._animate_explorer_icons)
        return frames

    def _animate_explorer_icons(self):
        """Advances animated folder GIF frames across visible Original and Completed overlays."""
        try:
            if not hasattr(self, "tree") or not self.tree.winfo_exists():
                self._explorer_gif_animating = False
                return
            cache = getattr(self, "_folder_gif_cache", {})
            idx_map = getattr(self, "_folder_gif_idx", {})
            overlays = getattr(self, "_action_cell_overlays", {})
            any_animated = False
            for key, suffix in (("original", "_original"), ("completed", "_completed")):
                frames = cache.get(key)
                if not frames or len(frames) <= 1:
                    continue
                any_animated = True
                idx_map[key] = (idx_map.get(key, 0) + 1) % len(frames)
                frame_img = frames[idx_map[key]]
                for k, lbl in list(overlays.items()):
                    if k.endswith(suffix) and lbl.winfo_exists() and lbl.winfo_ismapped():
                        if str(lbl.cget("image")):
                            lbl.configure(image=frame_img)
            if any_animated:
                self.after(70, self._animate_explorer_icons)
            else:
                self._explorer_gif_animating = False
        except Exception:
            self._explorer_gif_animating = False

    def _get_original_folder_icon(self):
        """Returns the current Folder.gif frame for Original column."""
        frames = self._get_folder_gif_frames("original", ["Folder.gif", "Folder.png"], size=(18, 18))
        if not frames:
            return None
        idx = getattr(self, "_folder_gif_idx", {}).get("original", 0) % len(frames)
        return frames[idx]

    def _get_explorer_icon(self):
        """Returns the current Folder.gif frame for Completed column."""
        frames = self._get_folder_gif_frames("completed", ["Folder.gif", "Folder.png"], size=(18, 18))
        if not frames:
            return None
        idx = getattr(self, "_folder_gif_idx", {}).get("completed", 0) % len(frames)
        return frames[idx]

    def _get_photoshop_icon(self, active=True):
        """Loads Icon/photoshop.png (20x20): 100% opacity when Active, 40% opacity when Inactive."""
        attr = "_ps_icon_active_img" if active else "_ps_icon_inactive_img"
        if hasattr(self, attr) and getattr(self, attr):
            return getattr(self, attr)
        try:
            resample = Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS
            ps_path = os.path.join(get_icon_dir(), "photoshop.png")
            if os.path.isfile(ps_path):
                img = Image.open(ps_path).convert("RGBA").resize((20, 20), resample)
                if not active:
                    alpha = img.getchannel("A").point(lambda p: int(p * 0.40))
                    img.putalpha(alpha)
                tk_img = ImageTk.PhotoImage(img)
                setattr(self, attr, tk_img)
                return tk_img
            # Fallback if Icon/photoshop.png not found
            img = Image.new("RGBA", (18, 18), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            if active:
                draw.rounded_rectangle([0, 0, 17, 17], radius=3, fill="#1d4ed8", outline="#1e40af", width=1)
                txt_fill = "#FFFFFF"
            else:
                draw.rounded_rectangle([0, 0, 17, 17], radius=3, fill="#FFFFFF", outline="#1d4ed8", width=1)
                txt_fill = "#1d4ed8"
            try:
                fnt = ImageFont.truetype("segoeuib.ttf", 10)
            except Exception:
                fnt = ImageFont.load_default()
            draw.text((3, 2), "Ps", fill=txt_fill, font=fnt)
            tk_img = ImageTk.PhotoImage(img)
            setattr(self, attr, tk_img)
        except Exception:
            setattr(self, attr, None)
        return getattr(self, attr)

    def _update_column_group_headers(self):
        """Individual headings are used for Download, Transfer, Original, Completed, and Open In."""
        if hasattr(self, "_col_group_headers"):
            for lbl in list(self._col_group_headers.values()):
                try:
                    lbl.place_forget()
                except Exception:
                    pass

    def _update_action_cell_overlays(self, *args):
        """Places lightweight Label overlays over Make Local and Make Cloud cells with active vs. light/muted styling."""
        if not hasattr(self, "tree") or not self.tree.winfo_exists():
            return
        if not hasattr(self, "_action_cell_overlays"):
            self._action_cell_overlays = {}

        t = getattr(self, "theme", BRAND_THEMES.get(getattr(self, "theme_name", "light"), BRAND_THEMES["light"]))
        is_light = (getattr(self, "theme_name", "light") == "light")

        font_active = tkFont.Font(family="Segoe UI", size=9, weight="bold")
        font_dim = tkFont.Font(family="Segoe UI", size=9)

        if not hasattr(self, "_row_separators"):
            self._row_separators = {}

        children = self.tree.get_children()
        selected_set = set(self.tree.selection())
        active_keys = set()
        active_sep_keys = set()
        tree_w = max(self.tree.winfo_width(), 400)
        tree_h = self.tree.winfo_height()

        for iid in children:
            box_st = self.tree.bbox(iid, "status") or self.tree.bbox(iid, "#3")
            box_loc = self.tree.bbox(iid, "make_local") or self.tree.bbox(iid, "#6")
            box_cld = self.tree.bbox(iid, "make_online") or self.tree.bbox(iid, "#7")
            box_orig = self.tree.bbox(iid, "original") or self.tree.bbox(iid, "#8")
            box_comp = self.tree.bbox(iid, "completed") or self.tree.bbox(iid, "#9")
            box_ps = self.tree.bbox(iid, "completed_ps") or self.tree.bbox(iid, "#10")

            if not box_loc or not box_cld or (tree_h > 20 and box_loc[1] >= tree_h - 4):
                for col_name in ("status", "make_local", "make_online", "original", "completed", "completed_ps"):
                    k = f"{iid}_{col_name}"
                    if k in self._action_cell_overlays:
                        try:
                            self._action_cell_overlays[k].place_forget()
                        except Exception:
                            pass
                if iid in self._row_separators:
                    try:
                        self._row_separators[iid].place_forget()
                    except Exception:
                        pass
                continue

            cell_h = box_loc[3] - 1
            if tree_h > 20:
                cell_h = min(cell_h, tree_h - 2 - box_loc[1])
            if cell_h < 6:
                for col_name in ("status", "make_local", "make_online", "original", "completed", "completed_ps"):
                    k = f"{iid}_{col_name}"
                    if k in self._action_cell_overlays:
                        try:
                            self._action_cell_overlays[k].place_forget()
                        except Exception:
                            pass
                if iid in self._row_separators:
                    try:
                        self._row_separators[iid].place_forget()
                    except Exception:
                        pass
                continue

            vals = self.tree.item(iid, "values")
            if not vals or len(vals) < 7:
                continue

            status = str(vals[2]).strip()
            status_lower = status.lower()
            val_loc = str(vals[5]).strip()
            val_cld = str(vals[6]).strip()

            is_selected = iid in selected_set
            tags = self.tree.item(iid, "tags")
            if is_selected:
                row_bg = t.get("tree_select", "#F5F4FD")
            elif not is_light:
                row_bg = t.get("bg_card", "#161c36")
            elif "row_v1" in tags:
                row_bg = "#FCFDF4"
            else:
                row_bg = "#FFFFFF"

            cloud_active_fg = "#1d4ed8" if is_light else "#60a5fa"
            local_active_fg = "#DDB944"
            ftp_status_fg = "#9F00C5"
            dim_fg = ("#475569" if is_selected else "#64748b") if is_light else "#64748b"

            # Status column bold text & exact per-status colors
            if "local" in status_lower:
                st_fg = local_active_fg
            elif "dropbox" in status_lower or "online" in status_lower:
                st_fg = cloud_active_fg
            elif "ftp" in status_lower:
                st_fg = ftp_status_fg
            elif "not found" in status_lower:
                st_fg = "#b91c1c" if is_light else "#f87171"
            else:
                st_fg = "#1F1D2F" if is_light else t["text_main"]

            # Per User Requirements:
            # - Both Make Local & Make Cloud show hand2 cursor and remain clickable for Local/Dropbox/stuck states
            # - Status == "FTP" or Not Found: both are disabled ("-", dimmed, arrow)
            loc_clickable = bool(val_loc and val_loc not in ("-", "[ - ]"))
            cld_clickable = bool(val_cld and val_cld not in ("-", "[ - ]"))
            if "local" in status_lower:
                loc_fg = dim_fg
                loc_font = font_dim
                loc_cursor = "hand2" if loc_clickable else "arrow"
                cld_fg = cloud_active_fg
                cld_font = font_active
                cld_cursor = "hand2" if cld_clickable else "arrow"
            elif "dropbox" in status_lower or "online" in status_lower:
                loc_fg = local_active_fg
                loc_font = font_active
                loc_cursor = "hand2" if loc_clickable else "arrow"
                cld_fg = dim_fg
                cld_font = font_dim
                cld_cursor = "hand2" if cld_clickable else "arrow"
            elif "syncing" in status_lower or "%" in status_lower:
                loc_fg = local_active_fg
                loc_font = font_active
                loc_cursor = "hand2" if loc_clickable else "arrow"
                cld_fg = dim_fg
                cld_font = font_dim
                cld_cursor = "hand2" if cld_clickable else "arrow"
            elif "offloading" in status_lower:
                loc_fg = dim_fg
                loc_font = font_dim
                loc_cursor = "hand2" if loc_clickable else "arrow"
                cld_fg = cloud_active_fg
                cld_font = font_active
                cld_cursor = "hand2" if cld_clickable else "arrow"
            else:
                loc_fg = dim_fg
                loc_font = font_dim
                loc_cursor = "arrow"
                cld_fg = dim_fg
                cld_font = font_dim
                cld_cursor = "arrow"

            # Status Overlay Label (all text bold)
            if box_st:
                k_st = f"{iid}_status"
                active_keys.add(k_st)
                if k_st not in self._action_cell_overlays or not self._action_cell_overlays[k_st].winfo_exists():
                    lbl_st = tk.Label(self.tree, anchor="w", bd=0, highlightthickness=0, padx=4, pady=0)
                    lbl_st.bind("<Button-1>", lambda e, r=iid: self.tree.selection_set(r))
                    lbl_st.bind("<MouseWheel>", lambda e: self.tree.event_generate("<MouseWheel>", delta=e.delta, x=e.x, y=e.y))
                    self._action_cell_overlays[k_st] = lbl_st
                lbl_st = self._action_cell_overlays[k_st]
                lbl_st.configure(
                    text=status,
                    bg=row_bg,
                    fg=st_fg,
                    font=font_active,
                    cursor="arrow"
                )
                lbl_st.place(x=box_st[0], y=box_st[1], width=box_st[2], height=cell_h)

            # Make Local Overlay Label (left aligned)
            k_loc = f"{iid}_make_local"
            active_keys.add(k_loc)
            if k_loc not in self._action_cell_overlays or not self._action_cell_overlays[k_loc].winfo_exists():
                lbl_loc = tk.Label(self.tree, anchor="w", bd=0, highlightthickness=0, padx=4, pady=0)
                lbl_loc.bind("<Button-1>", lambda e, r=iid: self._on_local_cell_click(r))
                lbl_loc.bind("<MouseWheel>", lambda e: self.tree.event_generate("<MouseWheel>", delta=e.delta, x=e.x, y=e.y))
                self._action_cell_overlays[k_loc] = lbl_loc
            lbl_loc = self._action_cell_overlays[k_loc]
            lbl_loc.configure(
                text=val_loc,
                bg=row_bg,
                fg=loc_fg,
                font=loc_font,
                cursor=loc_cursor,
                anchor="w",
                padx=4
            )
            lbl_loc.place(x=box_loc[0], y=box_loc[1], width=box_loc[2], height=cell_h)

            # Make Cloud Overlay Label (left aligned)
            k_cld = f"{iid}_make_online"
            active_keys.add(k_cld)
            if k_cld not in self._action_cell_overlays or not self._action_cell_overlays[k_cld].winfo_exists():
                lbl_cld = tk.Label(self.tree, anchor="w", bd=0, highlightthickness=0, padx=4, pady=0)
                lbl_cld.bind("<Button-1>", lambda e, r=iid: self._on_cloud_cell_click(r))
                lbl_cld.bind("<MouseWheel>", lambda e: self.tree.event_generate("<MouseWheel>", delta=e.delta, x=e.x, y=e.y))
                self._action_cell_overlays[k_cld] = lbl_cld
            lbl_cld = self._action_cell_overlays[k_cld]
            lbl_cld.configure(
                text=val_cld,
                bg=row_bg,
                fg=cld_fg,
                font=cld_font,
                cursor=cld_cursor,
                anchor="w",
                padx=4
            )
            lbl_cld.place(x=box_cld[0], y=box_cld[1], width=box_cld[2], height=cell_h)

            # Original (FTP) Open Overlay (#8) - uses Icon/view_15505584.png + " Open"
            val_orig = str(vals[7]).strip() if len(vals) > 7 else "-"
            orig_clickable = bool(val_orig and val_orig not in ("-", "[ - ]"))
            if box_orig:
                k_orig = f"{iid}_original"
                active_keys.add(k_orig)
                if k_orig not in self._action_cell_overlays or not self._action_cell_overlays[k_orig].winfo_exists():
                    lbl_orig = tk.Label(self.tree, anchor="w", bd=0, highlightthickness=0, padx=4, pady=0)
                    lbl_orig.bind("<Button-1>", lambda e, r=iid: self._open_single_order_folder(r, target="original") if bool(self.tree.item(r, "values")[7] not in ("-", "[ - ]")) else self.tree.selection_set(r))
                    lbl_orig.bind("<MouseWheel>", lambda e: self.tree.event_generate("<MouseWheel>", delta=e.delta, x=e.x, y=e.y))
                    self._action_cell_overlays[k_orig] = lbl_orig
                lbl_orig = self._action_cell_overlays[k_orig]
                orig_icon = self._get_original_folder_icon() if orig_clickable else None
                if orig_icon:
                    lbl_orig.configure(
                        image=orig_icon,
                        text=" Open",
                        compound="left",
                        bg=row_bg,
                        fg=t["text_main"],
                        font=("Segoe UI", 9),
                        cursor="hand2"
                    )
                else:
                    lbl_orig.configure(
                        image="",
                        text="📁 Open" if orig_clickable else "-",
                        compound="none",
                        bg=row_bg,
                        fg=t["text_main"] if orig_clickable else dim_fg,
                        font=("Segoe UI", 9) if orig_clickable else font_dim,
                        cursor="hand2" if orig_clickable else "arrow"
                    )
                lbl_orig.place(x=box_orig[0], y=box_orig[1], width=box_orig[2], height=cell_h)

            # Completed Explorer Icon Overlay (#9) - Icon/Completed Folder.gif + " Open" (or "-")
            val_comp = str(vals[8]).strip() if len(vals) > 8 else "-"
            comp_clickable = bool(val_comp and val_comp not in ("-", "[ - ]"))
            if box_comp:
                k_comp = f"{iid}_completed"
                active_keys.add(k_comp)
                if k_comp not in self._action_cell_overlays or not self._action_cell_overlays[k_comp].winfo_exists():
                    lbl_comp = tk.Label(self.tree, anchor="w", bd=0, highlightthickness=0, padx=4, pady=0)
                    lbl_comp.bind("<Button-1>", lambda e, r=iid: self._open_single_order_folder(r, target="completed") if bool(self.tree.item(r, "values")[8] not in ("-", "[ - ]")) else self.tree.selection_set(r))
                    lbl_comp.bind("<MouseWheel>", lambda e: self.tree.event_generate("<MouseWheel>", delta=e.delta, x=e.x, y=e.y))
                    self._action_cell_overlays[k_comp] = lbl_comp
                lbl_comp = self._action_cell_overlays[k_comp]
                exp_icon = self._get_explorer_icon() if comp_clickable else None
                if exp_icon:
                    lbl_comp.configure(
                        image=exp_icon,
                        text=" Open",
                        compound="left",
                        bg=row_bg,
                        fg=t["text_main"],
                        font=("Segoe UI", 9),
                        cursor="hand2"
                    )
                else:
                    lbl_comp.configure(
                        image="",
                        text="📁 Open" if comp_clickable else "-",
                        compound="none",
                        bg=row_bg,
                        fg=t["text_main"] if comp_clickable else dim_fg,
                        font=("Segoe UI", 9) if comp_clickable else font_dim,
                        cursor="hand2" if comp_clickable else "arrow"
                    )
                lbl_comp.place(x=box_comp[0], y=box_comp[1], width=box_comp[2], height=cell_h)

            # Completed Photoshop Icon Overlay (#10) - Active (Local: Blue bg, White Ps) vs Inactive (Dropbox: White bg, Blue Ps)
            val_ps = str(vals[9]).strip() if len(vals) > 9 else "-"
            ps_present = bool(val_ps and val_ps not in ("-", "[ - ]"))
            ps_active = ps_present and ("local" in status_lower)
            if box_ps:
                k_ps = f"{iid}_completed_ps"
                active_keys.add(k_ps)
                if k_ps not in self._action_cell_overlays or not self._action_cell_overlays[k_ps].winfo_exists():
                    lbl_ps = tk.Label(self.tree, anchor="w", bd=0, highlightthickness=0, padx=6, pady=0)
                    lbl_ps.bind("<Button-1>", lambda e, r=iid: self._on_ps_cell_click(r))
                    lbl_ps.bind("<MouseWheel>", lambda e: self.tree.event_generate("<MouseWheel>", delta=e.delta, x=e.x, y=e.y))
                    self._action_cell_overlays[k_ps] = lbl_ps
                lbl_ps = self._action_cell_overlays[k_ps]
                ps_icon = self._get_photoshop_icon(active=ps_active) if ps_present else None
                if ps_icon:
                    lbl_ps.configure(
                        image=ps_icon,
                        text="",
                        bg=row_bg,
                        cursor="hand2" if ps_active else "arrow"
                    )
                else:
                    lbl_ps.configure(
                        image="",
                        text="Ps" if ps_present else "-",
                        bg=row_bg,
                        fg="#1d4ed8" if ps_present else dim_fg,
                        font=font_active if ps_present else font_dim,
                        cursor="hand2" if ps_active else "arrow"
                    )
                lbl_ps.place(x=box_ps[0], y=box_ps[1], width=box_ps[2], height=cell_h)

            # Thin 1px #E9E8F4 horizontal separator stroke with 14px white gradient fade on left & right edges
            sep_y = box_loc[1] + box_loc[3] - 1
            if tree_h <= 20 or sep_y < tree_h - 2:
                active_sep_keys.add(iid)
                sep_bg = "#FFFFFF" if is_light else t.get("bg_card", "#161c36")
                sep_mid = "#E9E8F4" if is_light else t.get("border", "#263056")
                if iid not in self._row_separators or not isinstance(self._row_separators[iid], tk.Canvas) or not self._row_separators[iid].winfo_exists():
                    if iid in self._row_separators:
                        try:
                            self._row_separators[iid].destroy()
                        except Exception:
                            pass
                    sep = tk.Canvas(self.tree, height=1, bd=0, highlightthickness=0, bg=sep_bg)
                    sep._last_sig = None
                    self._row_separators[iid] = sep
                sep = self._row_separators[iid]
                sig = (tree_w, sep_bg, sep_mid)
                if getattr(sep, "_last_sig", None) != sig:
                    sep.configure(bg=sep_bg)
                    sep.delete("all")
                    fade = min(14, max(tree_w // 4, 1))
                    r1, g1, b1 = int(sep_bg[1:3], 16), int(sep_bg[3:5], 16), int(sep_bg[5:7], 16)
                    r2, g2, b2 = int(sep_mid[1:3], 16), int(sep_mid[3:5], 16), int(sep_mid[5:7], 16)
                    for fi in range(fade):
                        ratio = (fi + 1) / fade
                        col = f"#{int(r1 + (r2 - r1) * ratio):02x}{int(g1 + (g2 - g1) * ratio):02x}{int(b1 + (b2 - b1) * ratio):02x}"
                        sep.create_line(fi, 0, fi + 1, 0, fill=col)
                        sep.create_line(tree_w - 1 - fi, 0, tree_w - fi, 0, fill=col)
                    if tree_w > fade * 2:
                        sep.create_line(fade, 0, tree_w - fade, 0, fill=sep_mid)
                    sep._last_sig = sig
                sep.place(x=0, y=sep_y, width=tree_w, height=1)
            elif iid in self._row_separators:
                try:
                    self._row_separators[iid].place_forget()
                except Exception:
                    pass

        for k in list(self._action_cell_overlays.keys()):
            if k not in active_keys:
                try:
                    self._action_cell_overlays[k].destroy()
                except Exception:
                    pass
                self._action_cell_overlays.pop(k, None)

        for k in list(self._row_separators.keys()):
            if k not in active_sep_keys:
                try:
                    self._row_separators[k].destroy()
                except Exception:
                    pass
                self._row_separators.pop(k, None)

        self._update_column_group_headers()

    def _clear_action_cell_overlays(self):
        """Hides and destroys all action cell overlays and row separators."""
        if hasattr(self, "_action_cell_overlays") and self._action_cell_overlays:
            for lbl in list(self._action_cell_overlays.values()):
                try:
                    lbl.destroy()
                except Exception:
                    pass
            self._action_cell_overlays.clear()
        if hasattr(self, "_row_separators") and self._row_separators:
            for sep in list(self._row_separators.values()):
                try:
                    sep.destroy()
                except Exception:
                    pass
            self._row_separators.clear()

    def _update_all_tree_overlays(self, *args):
        self._update_order_id_overlay_positions()
        self._update_action_cell_overlays()

    def _on_tree_yview(self, *args):
        if hasattr(self, "tree") and self.tree.winfo_exists():
            self.tree.yview(*args)
        self._update_all_tree_overlays()

    def _on_tree_click(self, event):
        region = self.tree.identify_region(event.x, event.y)
        if region in ("separator", "heading"):
            self._dragging_col_sep = True
            self.after_idle(self._update_all_tree_overlays)
            return

        col = self.tree.identify_column(event.x)
        row_id = self.tree.identify_row(event.y)
        if not row_id:
            self._clear_order_id_highlights()
            return

        self._drag_start_row = row_id

        if col == "#0":
            # Dedicated Checkbox column
            self._clear_order_id_highlights()
            self._drag_mode = "check"
            cur = self.order_checkboxes.get(row_id, "☐")
            self._drag_check_val = "☐" if cur == "☑" else "☑"
            self._toggle_row_checkbox(row_id)
            return "break"

        elif col == "#1":
            # Dedicated Order ID column (Select & highlight like text, copy with mouse / Ctrl+C)
            self._drag_mode = "select"
            self.tree.focus_set()
            self._highlight_order_id_rows([row_id])
            info = self.resolved_orders.get(row_id)
            vals = self.tree.item(row_id, "values")
            raw_id = info.get("order_id") if info else (vals[0] if vals and len(vals) > 0 else "")
            clean_oid = str(raw_id).lstrip("#").strip() if raw_id else str(row_id).split("_")[0].lstrip("#")
            if clean_oid:
                self.clipboard_clear()
                self.clipboard_append(f"#{clean_oid}")
                self.update_idletasks()
                self.status_var.set(f"📋 Copied Order ID: #{clean_oid} (Drag or press Ctrl+C for range)")
            return

        elif col == "#6":
            # Column 6: 'Make Local'
            vals = self.tree.item(row_id, "values")
            btn_text = vals[5] if len(vals) > 5 else ""
            if "local" in btn_text.lower():
                self._make_single_order_local(row_id)
            return "break"

        elif col == "#7":
            # Column 7: 'Make Cloud'
            vals = self.tree.item(row_id, "values")
            btn_text = vals[6] if len(vals) > 6 else ""
            if "online" in btn_text.lower() or "cloud" in btn_text.lower():
                self._make_single_order_online(row_id)
            return "break"

        elif col == "#8":
            # Column 8: 'Original' (FTP)
            vals = self.tree.item(row_id, "values")
            btn_text = vals[7] if len(vals) > 7 else ""
            if "open" in btn_text.lower():
                self.tree.selection_set(row_id)
                self._open_single_order_folder(row_id, target="original")
            return "break"

        elif col == "#9":
            # Column 9: 'Completed' Explorer icon
            vals = self.tree.item(row_id, "values")
            btn_text = vals[8] if len(vals) > 8 else ""
            if btn_text and btn_text not in ("-", "[ - ]"):
                self.tree.selection_set(row_id)
                self._open_single_order_folder(row_id, target="completed")
            return "break"

        elif col == "#10":
            # Column 10: 'Completed' Photoshop icon (active when Local)
            self._on_ps_cell_click(row_id)
            return "break"

        else:
            self._clear_order_id_highlights()

    def _on_tree_drag_motion(self, event):
        if getattr(self, "_dragging_col_sep", False):
            self.after_idle(self._update_all_tree_overlays)
            return
        if not getattr(self, "_drag_start_row", None):
            return
        cur_row = self.tree.identify_row(event.y)
        if not cur_row:
            return
        children = list(self.tree.get_children())
        if self._drag_start_row not in children or cur_row not in children:
            return
        idx1 = children.index(self._drag_start_row)
        idx2 = children.index(cur_row)
        start_idx, end_idx = min(idx1, idx2), max(idx1, idx2)
        range_rows = children[start_idx : end_idx + 1]

        if getattr(self, "_drag_mode", "select") == "check":
            target_val = getattr(self, "_drag_check_val", "☑")
            for r in range_rows:
                self.order_checkboxes[r] = target_val
                img = self.chk_checked_img if target_val == "☑" else self.chk_unchecked_img
                self.tree.item(r, image=img)
            self._update_master_checkbox_state()
        elif getattr(self, "_drag_mode", None) == "select":
            self._highlight_order_id_rows(range_rows)
            self.status_var.set(f"Selected {len(range_rows)} order(s). Press Ctrl+C to copy.")

    def _on_tree_drag_release(self, event):
        if getattr(self, "_dragging_col_sep", False):
            self._dragging_col_sep = False
            self.after_idle(self._update_all_tree_overlays)
            return
        if getattr(self, "_drag_mode", None) == "select" and getattr(self, "_selected_order_ids", None):
            oids = []
            for s in self._selected_order_ids:
                info = self.resolved_orders.get(s)
                vals = self.tree.item(s, "values")
                raw_id = info.get("order_id") if info else (vals[0] if vals and len(vals) > 0 else "")
                clean_oid = str(raw_id).lstrip("#").strip() if raw_id else str(s).split("_")[0].lstrip("#")
                if clean_oid:
                    oids.append(f"#{clean_oid}")
            if oids:
                self.clipboard_clear()
                self.clipboard_append("\n".join(oids))
                self.update_idletasks()
                if len(oids) > 1:
                    self.status_var.set(f"📋 Copied {len(oids)} Order IDs to clipboard (or press Ctrl+C)")
        self._drag_start_row = None
        self._drag_mode = None

    def _on_space_key(self, event=None):

        for iid in self.tree.selection():

            self._toggle_row_checkbox(iid)

    def _copy_selected_order_ids(self, event=None):

        selected_iids = getattr(self, "_selected_order_ids", []) or list(self.tree.selection())

        checked_iids = [k for k, v in self.order_checkboxes.items() if v == "☑"]

        # Prioritize explicitly selected/highlighted rows, otherwise fall back to checked rows or all rows
        if selected_iids:
            target_iids = selected_iids
        elif checked_iids:
            target_iids = checked_iids
        else:
            target_iids = list(self.tree.get_children())

        if not target_iids:

            self.status_var.set("No order IDs to copy.")

            return

        order_ids = []

        for iid in target_iids:

            info = self.resolved_orders.get(iid)

            if info and info.get("order_id"):

                oid = str(info["order_id"]).strip().lstrip("#")

            else:
                vals = self.tree.item(iid, "values")
                if vals and len(vals) > 0 and vals[0]:
                    oid = str(vals[0]).strip().lstrip("#")
                else:
                    oid = str(iid).split("_")[0].lstrip("#")

            if oid and oid not in order_ids:

                order_ids.append(oid)

        if order_ids:

            clipboard_text = "\n".join(f"#{oid}" for oid in order_ids)

            self.clipboard_clear()

            self.clipboard_append(clipboard_text)

            self.update_idletasks()

            sample = f"#{order_ids[0]}" if len(order_ids) == 1 else f"{len(order_ids)} Order ID(s)"
            self.status_var.set(f"📋 Copied {sample} to clipboard.")

        else:

            self.status_var.set("No valid Order IDs found to copy.")

    def _open_dropbox_folder(self):

        p = self.path_var.get().strip() if hasattr(self, "path_var") else ""

        if p and os.path.isdir(p):

            os.startfile(p)

        else:

            messagebox.showerror("Folder Not Found", "The configured Dropbox folder does not exist.\nPlease configure a valid folder in Settings.", parent=self)

    def _open_settings(self):
        # Acknowledge update indicator on settings button
        if hasattr(self, "settings_btn") and self.settings_btn.winfo_exists():
            t = self.theme
            is_light = (self.theme_name == "light")
            self.settings_btn.configure(
                text="Settings",
                fg_color="#FFFFFF" if is_light else "#1E293B",
                hover_color="#F1F5F9" if is_light else "#334155",
                text_color=t["text_main"],
                border_color=t["border"]
            )

        # Focus or deiconify existing Settings dialog cleanly
        dlg = getattr(self, "settings_dialog", None)
        if dlg is not None:
            try:
                if dlg.winfo_exists():
                    dlg.deiconify()
                    dlg.attributes("-topmost", False)
                    dlg.lift()
                    dlg.focus_force()
                    pass
                    return
            except Exception:
                pass
            self.settings_dialog = None

        self.settings_dialog = SettingsDialog(self)
        try:
            self.settings_dialog.attributes("-topmost", False)
            self.settings_dialog.lift()
            self.settings_dialog.focus_force()
            pass
        except Exception:
            pass

    def _set_theme(self, new_theme):
        if new_theme not in BRAND_THEMES:
            return
        self.theme_name = new_theme
        self.config_data["theme"] = self.theme_name
        save_config(self.config_data)
        t = BRAND_THEMES[new_theme]
        self.theme = t
        is_light = (new_theme == "light")

        btn_bg = "#FFFFFF" if is_light else "#1E293B"
        btn_hover = "#F1F5F9" if is_light else "#334155"
        btn_hover_subtle = "#F8FAFC" if is_light else "#334155"

        # 1. Instant CustomTkinter appearance mode switch
        ctk.set_appearance_mode(new_theme)
        self.configure(fg_color=t["bg_canvas"])

        # 2. Update Header Brand Title, Version badge, Tagline & Action Buttons
        if hasattr(self, "app_title_lbl") and self.app_title_lbl.winfo_exists():
            self.app_title_lbl.configure(text_color=t["text_main"])

        if hasattr(self, "app_tagline_lbl") and self.app_tagline_lbl.winfo_exists():
            self.app_tagline_lbl.configure(text_color=t["text_muted"])

        if hasattr(self, "app_ver_lbl") and self.app_ver_lbl.winfo_exists():
            self.app_ver_lbl.configure(
                fg_color=t["primary"],
                text_color="#FFFFFF" if is_light else "#0B1120"
            )

        has_unread = bool(getattr(self, "unread_notifications", 0) > 0)
        has_update = bool(getattr(self, "available_update", None))

        if hasattr(self, "header_update_btn") and self.header_update_btn.winfo_exists():
            self.header_update_btn.configure(
                fg_color=t["primary"],
                hover_color=t["primary_hover"],
                text_color="#FFFFFF" if is_light else "#0B1120"
            )

        if hasattr(self, "settings_btn") and self.settings_btn.winfo_exists():
            s_text = "Settings 🔴" if (has_update or has_unread) else "Settings"
            self.settings_btn.configure(
                text=s_text,
                fg_color=btn_bg,
                hover_color=btn_hover,
                text_color=t["text_main"],
                border_color=t["border"]
            )

        if hasattr(self, "notification_btn") and self.notification_btn.winfo_exists():
            if not getattr(self, "_is_blinking", False):
                self.notification_btn.configure(
                    text="🔔 Alerts",
                    fg_color=btn_bg,
                    hover_color=btn_hover,
                    text_color=t["text_main"],
                    border_color=t["border"]
                )

        if hasattr(self, "leftover_btn") and self.leftover_btn.winfo_exists():
            self.leftover_btn.configure(
                fg_color=btn_bg,
                hover_color=btn_hover,
                text_color=t["text_main"],
                border_color=t["border"]
            )

        # 3. Update Control Strip Pill Cards and Buttons
        for attr in ["card_vendors", "card_open_dropbox", "card_local", "card_drive"]:
            c = getattr(self, attr, None)
            if c and isinstance(c, ctk.CTkFrame) and c.winfo_exists():
                c.configure(fg_color=t["bg_card"], border_color=t["border"])

        if hasattr(self, "vendor_btn") and self.vendor_btn.winfo_exists():
            self.vendor_btn.configure(
                text_color=t["text_main"],
                hover_color="#F1F5F9" if is_light else "#253349"
            )

        if hasattr(self, "btn_open_dropbox") and self.btn_open_dropbox.winfo_exists():
            self.btn_open_dropbox.configure(
                text_color=t["text_main"],
                hover_color="#F1F5F9" if is_light else "#253349"
            )

        if hasattr(self, "local_metric_lbl") and self.local_metric_lbl.winfo_exists():
            self.local_metric_lbl.configure(text_color=t["success"])

        if hasattr(self, "refresh_local_btn") and self.refresh_local_btn.winfo_exists():
            self.refresh_local_btn.configure(
                text_color=t["text_muted"],
                hover_color="#F1F5F9" if is_light else "#253349"
            )

        if hasattr(self, "card_drive") and self.card_drive.winfo_exists():
            drive_bg = t["bg_card"]
            drive_border = t["border"]
            drive_fg = t["primary"] if is_light else t["secondary"]
            self.card_drive.configure(fg_color=drive_bg, border_color=drive_border)
            if hasattr(self, "drive_metric_lbl") and self.drive_metric_lbl.winfo_exists():
                self.drive_metric_lbl.configure(text_color=drive_fg)

        # 4. Update Left Card (Paste Drawer)
        if hasattr(self, "card_left") and self.card_left.winfo_exists():
            self.card_left.configure(fg_color=t["bg_card"], border_color=t["border"])

        if hasattr(self, "paste_title_lbl") and self.paste_title_lbl.winfo_exists():
            self.paste_title_lbl.configure(text_color=t["text_main"])

        if hasattr(self, "count_lbl") and self.count_lbl.winfo_exists():
            self.count_lbl.configure(text_color=t["text_muted"])

        if hasattr(self, "btn_toggle_sidebar") and self.btn_toggle_sidebar.winfo_exists():
            self.btn_toggle_sidebar.configure(text_color=t["text_main"], border_color=t["border"], hover_color="#F1F5F9" if is_light else "#253349")
        elif hasattr(self, "btn_hide_left") and self.btn_hide_left.winfo_exists():
            self.btn_hide_left.configure(text_color=t["text_main"], border_color=t["border"], hover_color="#F1F5F9" if is_light else "#253349")

        if hasattr(self, "clear_top_btn") and self.clear_top_btn.winfo_exists() and self.clear_top_btn is not getattr(self, "paste_btn", None):
            self.clear_top_btn.configure(text_color=t["text_muted"], border_color=t["border"], hover_color="#F1F5F9" if is_light else "#253349")

        if hasattr(self, "input_text") and self.input_text.winfo_exists():
            self.input_text.configure(
                fg_color=t["bg_input"],
                text_color=t["text_main"],
                border_color=t["border"]
            )

        has_content = bool(self.input_text.get("1.0", "end-1c").strip()) if hasattr(self, "input_text") and self.input_text.winfo_exists() else False

        if hasattr(self, "paste_btn") and self.paste_btn.winfo_exists():
            if has_content:
                self.paste_btn.configure(
                    fg_color=btn_bg,
                    hover_color="#FEE2E2" if is_light else "#7F1D1D",
                    text_color=t["danger"],
                    border_color=t["border"]
                )
            else:
                self.paste_btn.configure(
                    fg_color=btn_bg,
                    hover_color=btn_hover_subtle,
                    text_color=t["primary"],
                    border_color=t["border"]
                )

        if hasattr(self, "btn_clean_dedup") and self.btn_clean_dedup.winfo_exists():
            if getattr(self, "input_cleaned", False):
                self.btn_clean_dedup.configure(
                    state="normal",
                    text="✔ Clean Duplicate",
                    fg_color=t["success"],
                    hover_color=t["success_hover"],
                    text_color="#FFFFFF"
                )
            elif has_content:
                self.btn_clean_dedup.configure(
                    state="normal",
                    text="🧹 Clean Duplicate",
                    fg_color=btn_bg,
                    hover_color=btn_hover_subtle,
                    text_color=t["text_main"]
                )
            else:
                self.btn_clean_dedup.configure(
                    state="disabled",
                    text="🧹 Clean Duplicate",
                    fg_color=t.get("btn_disabled_bg", "#F1F5F9" if is_light else "#1E293B"),
                    hover_color=t.get("btn_disabled_bg", "#F1F5F9" if is_light else "#1E293B"),
                    text_color=t.get("btn_disabled_fg", "#94A3B8" if is_light else "#64748B")
                )

        if hasattr(self, "btn_add_to_sync") and self.btn_add_to_sync.winfo_exists():
            if getattr(self, "input_cleaned", False):
                self.btn_add_to_sync.configure(
                    state="normal",
                    fg_color=t["primary"],
                    hover_color=t["primary_hover"],
                    text_color="#FFFFFF" if is_light else "#0B1120"
                )
            else:
                self.btn_add_to_sync.configure(
                    state="disabled",
                    fg_color=t.get("btn_disabled_bg", "#CBD5E1" if is_light else "#334155"),
                    text_color=t.get("btn_disabled_fg", "#94A3B8" if is_light else "#64748B")
                )

        # 5. Update Right Card (Search & Table)
        if hasattr(self, "card_right") and self.card_right.winfo_exists():
            self.card_right.configure(fg_color=t["bg_card"], border_color=t["border"])

        if hasattr(self, "search_box") and self.search_box.winfo_exists():
            s_border = "#94A3B8" if is_light else "#475569"
            s_bg = "#F8FAFC" if is_light else "#1E293B"
            self.search_box.configure(fg_color=s_bg, border_color=s_border, border_width=1)

        if hasattr(self, "search_icon_lbl") and self.search_icon_lbl.winfo_exists():
            self.search_icon_lbl.configure(text_color=t["text_muted"])

        if hasattr(self, "search_entry") and self.search_entry.winfo_exists():
            self.search_entry.configure(text_color=t["text_main"])

        if hasattr(self, "clear_search_btn") and self.clear_search_btn.winfo_exists():
            self.clear_search_btn.configure(text_color=t["text_muted"], hover_color="#F1F5F9" if is_light else "#253349")

        if hasattr(self, "make_online_top_btn") and self.make_online_top_btn.winfo_exists():
            self.make_online_top_btn.configure(fg_color=btn_bg, hover_color=btn_hover_subtle, text_color=t["text_main"], border_color=t["border"])

        if hasattr(self, "btn_scan_local") and self.btn_scan_local.winfo_exists():
            sec_fg = t["secondary_text"] if is_light else t["secondary"]
            self.btn_scan_local.configure(fg_color=btn_bg, hover_color=btn_hover_subtle, text_color=sec_fg, border_color=t["border"])

        if hasattr(self, "btn_clean_dashboard") and self.btn_clean_dashboard.winfo_exists():
            self.btn_clean_dashboard.configure(fg_color=btn_bg, hover_color=btn_hover_subtle, text_color=t["danger"], border_color=t["border"])

        if hasattr(self, "btn_remove_selected") and self.btn_remove_selected.winfo_exists():
            self.btn_remove_selected.configure(fg_color=btn_bg, hover_color=btn_hover_subtle, text_color=t["danger"], border_color=t["border"])

        if hasattr(self, "btn_order_review") and self.btn_order_review.winfo_exists():
            self.btn_order_review.configure(fg_color=btn_bg, hover_color=btn_hover_subtle, text_color=t["text_muted"], border_color=t["border"])

        # 6. Update ttk.Treeview in-place
        if hasattr(self, "style"):
            self.style.configure(
                "Custom.Treeview",
                background=t["bg_card"],
                foreground="#1F1D2F" if is_light else t["text_main"],
                fieldbackground=t["bg_card"],
                font=("Segoe UI", 10)
            )
            self.style.configure(
                "Custom.Treeview.Heading",
                background="#F8FAFC" if is_light else "#1E293B",
                foreground=t["text_muted"],
                font=("Segoe UI", 10, "bold")
            )
            self.style.map(
                "Custom.Treeview",
                background=[("selected", t["tree_select"])],
                foreground=[("selected", t["tree_select_fg"])]
            )

        self._create_checkbox_icons()
        if hasattr(self, "tree") and self.tree.winfo_exists():
            m_img = self.chk_master_checked_img if getattr(self, "master_checked", False) else self.chk_master_unchecked_img
            self.tree.heading("#0", text="", image=m_img, anchor="center")
            self.tree.heading("order_id", text="Order ID ˅", anchor="w")
            self.tree.heading("vendor", text="Vendor", image="", anchor="w")
            for iid in self.tree.get_children():
                chk = self.order_checkboxes.get(iid, "☐")
                row_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img
                self.tree.item(iid, image=row_img)
            self.tree.tag_configure("row_local", background=t["status_local_bg"], foreground=t["status_local_fg"])
            self.tree.tag_configure("row_syncing", background=t["status_sync_bg"], foreground=t["status_sync_fg"])
            self.tree.tag_configure("row_online", background=t["status_cloud_bg"], foreground=t["status_cloud_fg"])
            self.tree.tag_configure("row_notfound", background=t["status_notfound_bg"], foreground=t["status_notfound_fg"])
            self.tree.tag_configure("row_ftp", background=t.get("status_ftp_bg", "#FFFFFF"), foreground=t.get("status_ftp_fg", "#1F1D2F"))
            self.tree.tag_configure("row_v0", background="#FFFFFF" if is_light else t["bg_card"], foreground="#1F1D2F" if is_light else t["text_main"])
            self.tree.tag_configure("row_v1", background="#FCFDF4" if is_light else t["bg_card"], foreground="#1F1D2F" if is_light else t["text_main"])
            self._update_all_tree_overlays()

        # 7. Update Context Menu
        if hasattr(self, "context_menu") and self.context_menu:
            try:
                self.context_menu.configure(bg=t["bg_card"], fg=t["text_main"], activebackground=t["primary"])
            except Exception:
                pass

        # 8. Update Bottom Action Dock
        if hasattr(self, "btn_make_local_all") and self.btn_make_local_all.winfo_exists():
            self.btn_make_local_all.configure(
                fg_color=t["action_btn_make_local_bg"],
                hover_color=t["primary_hover"],
                text_color=t["action_btn_make_local_fg"]
            )

        if hasattr(self, "btn_make_online_all") and self.btn_make_online_all.winfo_exists():
            self.btn_make_online_all.configure(
                fg_color=t["action_btn_free_space_bg"],
                hover_color=t["secondary_hover"],
                text_color=t["action_btn_free_space_fg"]
            )

        if hasattr(self, "btn_pause") and self.btn_pause.winfo_exists():
            self.btn_pause.configure(
                fg_color=t["action_btn_pause_bg"],
                text_color=t["action_btn_pause_fg"]
            )

        if hasattr(self, "btn_stop") and self.btn_stop.winfo_exists():
            self.btn_stop.configure(
                fg_color=t["action_btn_stop_bg"],
                text_color=t["action_btn_stop_fg"]
            )

        if hasattr(self, "total_lbl") and self.total_lbl and self.total_lbl.winfo_exists():
            self.total_lbl.configure(text_color=t["text_main"])

        if hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl and self.speed_eta_lbl.winfo_exists():
            self.speed_eta_lbl.configure(text_color=t["primary"])

        if hasattr(self, "total_progress") and self.total_progress and self.total_progress.winfo_exists():
            self.total_progress.configure(fg_color="#DCE9F5" if is_light else "#253349", progress_color=t["primary"])

        if hasattr(self, "status_pill_lbl") and self.status_pill_lbl.winfo_exists():
            self.status_pill_lbl.configure(text_color=t["text_muted"])

        # 9. Update open SettingsDialog in-place
        if hasattr(self, "settings_dialog") and self.settings_dialog and self.settings_dialog.winfo_exists():
            try:
                self.settings_dialog._apply_dialog_theme(t)
            except Exception:
                pass

    def _open_update_from_header(self):
        if hasattr(self, "available_update") and self.available_update:
            u = self.available_update
            UpdateDialog(
                self,
                latest_tag=u.get("tag", CURRENT_VERSION),
                current_ver=CURRENT_VERSION,
                release_body=u.get("body", "Bug fixes and improvements."),
                download_url=u.get("download_url") or u.get("url") or ""
            )

    def _show_update_available(self, latest_tag, release_body, download_url, silent=False):
        self.available_update = {
            "tag": latest_tag,
            "body": release_body,
            "download_url": download_url,
            "url": download_url
        }
        self.unread_notifications = 1

        t = self.theme
        is_light = (self.theme_name == "light")

        # 1. Show elegant 1-Click Update Pill directly in the Header
        if hasattr(self, "header_update_btn") and self.header_update_btn.winfo_exists():
            self.header_update_btn.configure(
                text=f"🚀 Update Ready: {latest_tag}",
                fg_color=t["primary"],
                hover_color=t["primary_hover"],
                text_color="#FFFFFF" if is_light else "#0B1120"
            )
            self.header_update_btn.pack(side="right", padx=(0, 8), before=self.settings_btn)

        # 2. Update Settings button badge gently without intrusive blinking
        if hasattr(self, "header_update_btn") and self.header_update_btn.winfo_exists():
            self.header_update_btn.configure(
                fg_color=t["primary"],
                hover_color=t["primary_hover"],
                text_color="#FFFFFF" if is_light else "#0B1120"
            )

        if hasattr(self, "settings_btn") and self.settings_btn.winfo_exists():
            self.settings_btn.configure(text="Settings 🔴")

        # 3. Synchronize open SettingsDialog if alive
        if hasattr(self, "settings_dialog") and self.settings_dialog and self.settings_dialog.winfo_exists():
            try:
                self.settings_dialog.btn_status.configure(
                    text=f"🚀 Update Available: {latest_tag}",
                    state="normal",
                    fg_color=t["primary"],
                    command=self.settings_dialog._open_update_dialog
                )
            except Exception:
                pass

        if not silent:
            UpdateDialog(self, latest_tag, CURRENT_VERSION, release_body, download_url)
    def _start_notification_blink(self):
        self._is_blinking = True
        self._blink_state = False
        self._run_blink_cycle()

    def _run_blink_cycle(self):
        if not getattr(self, "_is_blinking", False):
            return
        if not hasattr(self, "notification_btn") or not self.notification_btn.winfo_exists():
            return
        self._blink_state = not self._blink_state
        is_light = (getattr(self, "theme_name", "light") == "light")
        if self._blink_state:
            self.notification_btn.configure(
                text="🔔 1",
                fg_color="#EF4444",
                text_color="#FFFFFF"
            )
        else:
            self.notification_btn.configure(
                text="🔔 1",
                fg_color="#FEE2E2" if is_light else "#450A0A",
                text_color="#EF4444"
            )
        self.after(550, self._run_blink_cycle)

    def _stop_notification_blink(self):
        self._is_blinking = False
        is_light = (getattr(self, "theme_name", "light") == "light")
        t = self.theme
        if hasattr(self, "notification_btn") and self.notification_btn.winfo_exists():
            self.notification_btn.configure(
                text="🔔",
                fg_color="#FFFFFF" if is_light else "#1E293B",
                text_color=t["text_muted"]
            )

    def _open_order_review(self):

        OrderReviewDialog(self)

    def _open_local_clean(self):

        LocalCleanDialog(self)

    def _open_notification_center(self):
        self._stop_notification_blink()

        self.unread_notifications = 0

        self._update_notification_badge()

        NotificationCenterDialog(self, available_update=self.available_update)

    def _update_notification_badge(self):

        t = self.theme

        if getattr(self, "unread_notifications", 0) > 0 and self.available_update:

            self.notification_btn.config(

                text="🔔 1",

                bg=t["accent"],

                fg="#000000",

                font=("Segoe UI", 8, "bold")

            )

        else:

            self.notification_btn.config(

                text="🔔",

                bg=t["bg_card"],

                fg=t["text_muted"],

                font=("Segoe UI", 9)

            )

    def _remove_selected_from_dashboard(self, event=None):
        if self.is_running:
            messagebox.showwarning("Busy", "Cannot remove orders while a process is running.", parent=self)
            return

        selected_iids = list(self.tree.selection())
        checked_iids = [k for k, v in self.order_checkboxes.items() if v == "☑" and (self.tree.exists(k) or k in self.table_items)]
        target_iids = list(dict.fromkeys(selected_iids + checked_iids))

        if not target_iids:
            self.status_var.set("⚠️ Please select or check order(s) to remove.")
            messagebox.showinfo("No Selection", "Please select or check the row(s) you wish to remove from the dashboard.", parent=self)
            return

        count = len(target_iids)
        msg = f"Remove {count} selected order(s) from the processing list?" if count > 1 else f"Remove order #{str(target_iids[0]).split('_')[0].lstrip('#')} from the processing list?"
        if not messagebox.askyesno("Remove Orders", msg, parent=self):
            return

        for iid in target_iids:
            if self.tree.exists(iid):
                self.tree.delete(iid)
            self.resolved_orders.pop(iid, None)
            self.table_items.pop(iid, None)
            self.order_checkboxes.pop(iid, None)
            self.order_file_whitelists.pop(iid, None)

        # Update total count & metrics in footer
        tot_cnt = len(self.table_items)
        loc_cnt = sum(1 for v in self.table_items.values() if len(v) > 2 and "local" in str(v[2]).lower())
        if hasattr(self, "total_lbl") and self.total_lbl:
            if tot_cnt > 0 and loc_cnt > 0:
                self.total_lbl.configure(text=f"Total Orders in Dashboard: {tot_cnt} ({loc_cnt} Local, {tot_cnt - loc_cnt} Cloud)")
            else:
                self.total_lbl.configure(text=f"Total Orders in Dashboard: {tot_cnt}")
        if hasattr(self, "total_progress") and self.total_progress:
            self.total_progress.set(loc_cnt / max(tot_cnt, 1) if tot_cnt > 0 else 0.0)

        # Update master checkbox status
        if not self.tree.get_children():
            self.master_checked = False
            self.tree.heading("#0", text="", image=self.chk_master_unchecked_img, anchor="center")

        self.status_var.set(f"🗑️ Removed {count} order(s) from dashboard.")
        self._apply_row_color_tags()
        self._update_all_tree_overlays()
        self._update_table_header_metrics()

    def _update_table_header_metrics(self):
        """Dynamically computes total quantity and size metrics and updates treeview headings (Point 2 & Point 3)."""
        tot_files = 0
        tot_bytes = 0
        loc_cnt = 0
        cloud_cnt = 0

        for key, vals in self.table_items.items():
            # vals: (order_id, vendor, status, files, size, make_local, make_online, open)
            info = self.resolved_orders.get(key, {})
            f_val = info.get("files")
            if (f_val is None or f_val == 0) and len(vals) > 3:
                s = str(vals[3]).split("/")[-1].strip()
                try:
                    f_val = int(s)
                except Exception:
                    f_val = 0
            tot_files += int(f_val or 0)

            b_val = info.get("size_bytes")
            if (not b_val or b_val == 0) and len(vals) > 4:
                s_part = str(vals[4]).split("/")[-1].strip()
                b_val = parse_bytes_str(s_part)
            tot_bytes += int(b_val or 0)

            st = str(vals[2] if len(vals) > 2 else (vals[1] if len(vals) > 1 else "")).lower()
            v_name = str(vals[1] if len(vals) > 1 else "").lower()
            if "local" in st:
                loc_cnt += 1
            elif "not found" in st or "ftp" in st or v_name in ("original", "ftp"):
                pass
            else:
                cloud_cnt += 1

        tot_sz_str = format_bytes(tot_bytes)
        try:
            self.tree.heading("files", text=f"Files ({tot_files})")
            self.tree.heading("size", text=f"File Size ({tot_sz_str})")
            self.tree.heading("make_local", text="Download")
            self.tree.heading("make_online", text="Transfer")
        except Exception:
            pass
        self._update_action_cell_overlays()

    def _order_group_sort_key(self, item):
        k, vals = item
        info = self.resolved_orders.get(k, {})
        raw_id = info.get("order_id") if info else (vals[0] if vals and len(vals) > 0 else "")
        clean_id = normalize_order_id(str(raw_id) or str(k).split("_")[0])
        vendor = str(vals[1]) if len(vals) > 1 else ""
        is_orig = 1 if (vendor in ("Original", "FTP") or str(k).endswith("_ftp")) else 0
        num_id = int(clean_id) if clean_id.isdigit() else clean_id
        return (num_id, is_orig)

    def _apply_row_color_tags(self):
        """Applies #EBE9FB for all status rows / first vendor, and #F5F4FD for subsequent vendors of the same order."""
        if not hasattr(self, "tree") or not self.tree.winfo_exists():
            return
        children = list(self.tree.get_children())
        groups = {}
        for iid in children:
            cid = self._get_clean_order_id(iid)
            groups.setdefault(cid, []).append(iid)

        for cid, iids in groups.items():
            if len(iids) <= 1:
                iid = iids[0]
                vals = self.tree.item(iid, "values")
                st = str(vals[2]).lower() if vals and len(vals) > 2 else ""
                base_tag = "row_syncing" if ("syncing" in st or "%" in st) else ("row_ftp" if "ftp" in st else ("row_local" if "local" in st else ("row_notfound" if "not found" in st else "row_online")))
                self.tree.item(iid, tags=(base_tag,))
            else:
                for idx, iid in enumerate(iids):
                    self.tree.item(iid, tags=("row_v0" if idx == 0 else "row_v1",))

    def _reorder_table_by_order_group(self):
        """Ensures rows with the same order ID are grouped together and applies row color tags."""
        if not hasattr(self, "table_items") or not self.table_items:
            return

        sorted_items = dict(sorted(self.table_items.items(), key=self._order_group_sort_key))
        self.table_items = sorted_items

        if hasattr(self, "tree") and self.tree.winfo_exists():
            for idx, iid in enumerate(sorted_items.keys()):
                if self.tree.exists(iid):
                    try:
                        self.tree.move(iid, "", idx)
                    except Exception:
                        pass
            self._apply_row_color_tags()
            self._update_action_cell_overlays()

    def _get_clean_order_id(self, item_id):
        info = self.resolved_orders.get(item_id)
        if info and info.get("order_id"):
            return normalize_order_id(info["order_id"])
        if hasattr(self, "tree") and self.tree.exists(item_id):
            vals = self.tree.item(item_id, "values")
            if vals and len(vals) > 0:
                raw = str(vals[0]).strip().lstrip("#")
                if raw and raw not in ("-", "[ - ]"):
                    return normalize_order_id(raw)
            txt = self.tree.item(item_id, "text")
            if txt:
                return normalize_order_id(txt.strip().lstrip("#"))
        return normalize_order_id(str(item_id).split("_")[0])

    def _wait_if_order_paused(self, cid):
        while (cid in getattr(self, "paused_order_ids", set())) and not (self.stop_requested or (cid in getattr(self, "stopped_order_ids", set()))):
            time.sleep(0.2)

    def _on_tree_motion(self, event):
        if not hasattr(self, "tree") or not self.tree.winfo_exists():
            return
        col = self.tree.identify_column(event.x)
        row_id = self.tree.identify_row(event.y)
        if not row_id or not col:
            self.tree.configure(cursor="arrow")
            return
        if col in ("#0", "#1"):
            self.tree.configure(cursor="hand2")
        elif col in ("#6", "#7", "#8", "#9", "#10"):
            raw_item = self.tree.item(row_id, "values")
            vals = raw_item.get("values", ()) if isinstance(raw_item, dict) else raw_item
            col_map = {"#6": 5, "#7": 6, "#8": 7, "#9": 8, "#10": 9}
            idx = col_map.get(col, -1)
            cell_val = str(vals[idx]).strip() if vals and len(vals) > idx else ""
            status_val = str(vals[2]).strip().lower() if vals and len(vals) > 2 else ""
            if not cell_val or cell_val in ("-", "[ - ]"):
                self.tree.configure(cursor="arrow")
            elif col == "#10":
                self.tree.configure(cursor="hand2" if "local" in status_val else "arrow")
            else:
                self.tree.configure(cursor="hand2")
        else:
            self.tree.configure(cursor="arrow")

    def _on_tree_leave(self, event):
        if hasattr(self, "tree") and self.tree.winfo_exists():
            self.tree.configure(cursor="arrow")

    def _filter_main_table(self):

        query = self.search_var.get().strip().lower()

        self.tree.delete(*self.tree.get_children())
        self._clear_action_cell_overlays()

        sorted_items = dict(sorted(self.table_items.items(), key=self._order_group_sort_key))
        for key, vals in sorted_items.items():

            order_info = self.resolved_orders.get(key, {})

            order_id = str(vals[0] if len(vals) > 0 else (order_info.get("order_id") or str(key).split("_")[0])).lower()

            vendor = str(vals[1]).lower() if len(vals) > 1 else ""

            status = str(vals[2]).lower() if len(vals) > 2 else ""

            if not query or query in order_id or query in vendor or query in status:

                tag = "row_syncing" if ("syncing" in status or "%" in status) else ("row_ftp" if "ftp" in status else ("row_local" if "local" in status else ("row_notfound" if "not found" in status else "row_online")))

                chk = self.order_checkboxes.get(key, "☐")

                chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img

                self.tree.insert("", "end", iid=key, text="", image=chk_img, values=vals, tags=(tag,))

        self._apply_row_color_tags()
        self._update_table_header_metrics()

    def _clear_main_search(self):

        self.search_var.set("")

        self._filter_main_table()

    def _add_to_sync_list(self):

        """Parses order IDs and resolves their current state into the table without downloading yet."""

        if self.is_running:

            messagebox.showinfo("Busy", "A task is currently running. Please wait for it to finish.", parent=self)

            return

        if not getattr(self, "input_cleaned", False):

            messagebox.showinfo("Clean Duplicate Required", "Please click 'Clean Duplicate' before adding orders to the sync list.", parent=self)

            return

        orders, invalid = self._parse_order_ids()

        if not orders:

            messagebox.showwarning("No Orders", "Please paste or enter at least one Order ID.", parent=self)

            return

        base_path = self.path_var.get()

        if not base_path or not os.path.isdir(base_path):

            messagebox.showwarning("Invalid Dropbox Path", "Please configure a valid Dropbox Root path first.", parent=self)

            return

        selected_v = set(self.selected_vendors) if hasattr(self, "selected_vendors") and self.selected_vendors else None

        detected_vendors = list(getattr(self, "detected_vendors", []) or [])

        ftp_enabled = bool(getattr(self, "ftp_enabled", True))

        ftp_path = getattr(self, "ftp_path", DEFAULT_FTP_PATH)

        self._set_controls_running(True)

        self.status_var.set(f"Resolving {len(orders)} order(s) into sync list...")

        threading.Thread(
            target=self._thread_resolve_sync_list,
            args=(orders, base_path, selected_v, detected_vendors, ftp_enabled, ftp_path),
            daemon=True,
        ).start()

    def _thread_resolve_sync_list(self, orders, base_path, selected_v, detected_vendors, ftp_enabled, ftp_path):

        """Background worker: resolves order folders/files without touching Tk widgets."""

        try:

            vendor_index = build_vendor_index(base_path, selected_vendors=selected_v)

            full_vendor_index = None

            if selected_v and len(selected_v) < len(detected_vendors):

                # Only build the full index if a requested order is not present in the selected vendors.
                if any(not vendor_index.get(normalize_order_id(o), []) for o in orders):

                    full_vendor_index = build_vendor_index(base_path, selected_vendors=None)

            kernel32 = ctypes.windll.kernel32 if hasattr(ctypes, "windll") else None

            IGNORE_FILES = {"desktop.ini", ".dropbox", ".dropbox.attr", "thumbs.db"}

            # Refresh the FTP/NAS index in the worker thread (same 30s cache semantics as get_ftp_index).
            ftp_index = {}

            ftp_index_time = None

            update_ftp_cache = False

            if ftp_enabled:

                now = time.time()

                if not getattr(self, "ftp_index", None) or (now - getattr(self, "ftp_index_time", 0) > 300):

                    if ftp_path and os.path.isdir(ftp_path):

                        ftp_index = build_ftp_index(ftp_path)

                    else:

                        ftp_index = {}

                    ftp_index_time = now

                    update_ftp_cache = True

                else:

                    ftp_index = self.ftp_index or {}

            results = []

            for order_id in orders:

                clean_id = normalize_order_id(order_id)

                matches = vendor_index.get(clean_id, [])

                if not matches and selected_v and len(selected_v) < len(detected_vendors) and full_vendor_index is not None:

                    matches = full_vendor_index.get(clean_id, [])

                ftp_folder = None

                if ftp_enabled:

                    ftp_folder = ftp_index.get(clean_id)

                    if ftp_folder and not os.path.isdir(ftp_folder):

                        ftp_folder = None

                resolved_matches = []

                for match in matches:

                    vendor = match["vendor"]

                    order_dir = match["order_dir"]

                    folder_path = resolve_target_folder(order_dir)

                    file_list, total_size = collect_folder_files(folder_path)

                    total_files = len(file_list)

                    local_files = 0

                    local_bytes = 0

                    if kernel32 and file_list:

                        for fp in file_list:

                            if os.path.basename(fp).lower() in IGNORE_FILES:

                                continue

                            try:

                                attrs = kernel32.GetFileAttributesW(fp)

                                if attrs != -1 and not (attrs & FILE_ATTRIBUTE_RECALL_ON_DATA_ACCESS) and not (attrs & FILE_ATTRIBUTE_OFFLINE):

                                    local_files += 1

                                    local_bytes += os.path.getsize(fp)

                            except Exception:

                                pass

                    files_disp = f"{local_files} / {total_files}"

                    disp_size = f"{format_bytes(local_bytes)} / {format_bytes(total_size)}"

                    if local_files == total_files and total_files > 0:

                        status_text = "Local"

                        row_tag = "row_local"

                    elif local_files > 0:

                        status_text = f"Local ({local_files}/{total_files})"

                        row_tag = "row_local"

                    else:

                        status_text = "Dropbox"

                        row_tag = "row_online"

                    resolved_matches.append({
                        "vendor": vendor,
                        "folder_path": folder_path,
                        "total_files": total_files,
                        "total_size": total_size,
                        "status_text": status_text,
                        "row_tag": row_tag,
                        "files_disp": files_disp,
                        "disp_size": disp_size,
                    })

                ftp_only = None

                if not matches and ftp_folder:

                    file_list, total_size = collect_folder_files(ftp_folder)

                    total_files = len(file_list)

                    ftp_only = {
                        "ftp_folder": ftp_folder,
                        "total_files": total_files,
                        "total_size": total_size,
                        "files_disp": str(total_files),
                        "disp_size": format_bytes(total_size),
                    }

                results.append({
                    "clean_id": clean_id,
                    "ftp_folder": ftp_folder,
                    "matches": resolved_matches,
                    "has_matches": bool(matches),
                    "ftp_only": ftp_only,
                })

            self.dispatch_ui(lambda: self._run_apply_sync_list_results(results, ftp_index, ftp_index_time, update_ftp_cache))

        except Exception as exc:

            self.dispatch_ui(lambda: self._handle_sync_list_error(str(exc)))

        finally:

            self.dispatch_ui(lambda: self._set_controls_running(False))

    def _run_apply_sync_list_results(self, results, ftp_index, ftp_index_time, update_ftp_cache):

        """Runs the table update on the main thread and surfaces any apply-time error."""

        try:

            self._apply_sync_list_results(results, ftp_index, ftp_index_time, update_ftp_cache)

        except Exception as exc:

            self._handle_sync_list_error(str(exc))

    def _handle_sync_list_error(self, err_msg):

        """Reports a background sync-list resolution failure without leaving controls stuck."""

        self.status_var.set("Failed to resolve orders into sync list.")

        messagebox.showerror("Sync List Error", f"Could not resolve orders:\n{err_msg}", parent=self)

    def _apply_sync_list_results(self, results, ftp_index, ftp_index_time, update_ftp_cache):

        """Applies resolved sync-list rows to the table on the Tk main thread."""

        if update_ftp_cache:

            self.ftp_index = ftp_index

            self.ftp_index_time = ftp_index_time

        added_count = 0

        for result in results:

            clean_id = result["clean_id"]

            ftp_folder = result["ftp_folder"]

            resolved_matches = result["matches"]

            nf_key = f"{clean_id}_notfound"

            if (result["has_matches"] or ftp_folder) and self.tree.exists(nf_key):

                self.tree.delete(nf_key)

                self.table_items.pop(nf_key, None)

                self.resolved_orders.pop(nf_key, None)

            # 1) Handle Dropbox matches (if found in Dropbox)
            if result["has_matches"]:

                stale_ftp_key = f"{clean_id}_ftp"

                if self.tree.exists(stale_ftp_key):

                    self.tree.delete(stale_ftp_key)

                    self.table_items.pop(stale_ftp_key, None)

                    self.resolved_orders.pop(stale_ftp_key, None)

                    self.order_checkboxes.pop(stale_ftp_key, None)

                orig_disp = "📁 Open" if ftp_folder else "-"

                for match in resolved_matches:

                    vendor = match["vendor"]

                    folder_path = match["folder_path"]

                    total_files = match["total_files"]

                    total_size = match["total_size"]

                    status_text = match["status_text"]

                    row_tag = match["row_tag"]

                    files_disp = match["files_disp"]

                    disp_size = match["disp_size"]

                    item_key = f"{clean_id}_{vendor}"

                    # Prevent duplicate rows: remove any existing row for same clean_id and vendor
                    for existing_iid in list(self.tree.get_children()):

                        if existing_iid != item_key:

                            e_info = self.resolved_orders.get(existing_iid)

                            e_vals = self.tree.item(existing_iid, "values")

                            e_oid = normalize_order_id(e_info.get("order_id") if e_info else (e_vals[0] if e_vals else ""))

                            e_vendor = e_info.get("vendor") if e_info else (e_vals[1] if e_vals and len(e_vals) > 1 else "")

                            if e_oid == clean_id and e_vendor == vendor:

                                self.tree.delete(existing_iid)

                                self.table_items.pop(existing_iid, None)

                                self.resolved_orders.pop(existing_iid, None)

                                self.order_checkboxes.pop(existing_iid, None)

                    chk = self.order_checkboxes.get(item_key, "☐")

                    chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img

                    row_vals = (format_order_id_display(clean_id), vendor, status_text, files_disp, disp_size, "Local", "Cloud", orig_disp, "📁", "Ps")

                    if self.tree.exists(item_key):

                        self.tree.item(item_key, text="", image=chk_img, values=row_vals, tags=(row_tag,))

                    else:

                        self.tree.insert("", "end", iid=item_key, text="", image=chk_img, values=row_vals, tags=(row_tag,))

                    self.table_items[item_key] = row_vals

                    info = {
                        "order_id": clean_id,
                        "vendor": vendor,
                        "path": folder_path,
                        "ftp_path": ftp_folder,
                        "status": status_text,
                        "files": total_files,
                        "size_bytes": total_size
                    }

                    self.resolved_orders[item_key] = info

                    self.resolved_orders[clean_id] = info

                    self.resolved_orders[f"#{clean_id}"] = info

                    added_count += 1

            # 2) Handle FTP-only match (only when order is NOT in Dropbox; Original column opens FTP, Completed is '-')
            elif result["ftp_only"]:

                ftp_only = result["ftp_only"]

                ftp_folder = ftp_only["ftp_folder"]

                total_files = ftp_only["total_files"]

                total_size = ftp_only["total_size"]

                files_disp = ftp_only["files_disp"]

                disp_size = ftp_only["disp_size"]

                status_text = "FTP"

                row_tag = "row_ftp"

                vendor = "Original"

                item_key = f"{clean_id}_ftp"

                # Prevent duplicate FTP rows: remove any existing row for same clean_id and FTP/Original
                for existing_iid in list(self.tree.get_children()):

                    if existing_iid != item_key:

                        e_info = self.resolved_orders.get(existing_iid)

                        e_vals = self.tree.item(existing_iid, "values")

                        e_oid = normalize_order_id(e_info.get("order_id") if e_info else (e_vals[0] if e_vals else ""))

                        e_vendor = e_info.get("vendor") if e_info else (e_vals[1] if e_vals and len(e_vals) > 1 else "")

                        if e_oid == clean_id and (e_vendor in ("Original", "FTP") or str(existing_iid).endswith("_ftp")):

                            self.tree.delete(existing_iid)

                            self.table_items.pop(existing_iid, None)

                            self.resolved_orders.pop(existing_iid, None)

                            self.order_checkboxes.pop(existing_iid, None)

                chk = self.order_checkboxes.get(item_key, "☐")

                chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img

                row_vals = (format_order_id_display(clean_id), vendor, status_text, files_disp, disp_size, "-", "-", "📁 Open", "-", "-")

                if self.tree.exists(item_key):

                    self.tree.item(item_key, text="", image=chk_img, values=row_vals, tags=(row_tag,))

                else:

                    self.tree.insert("", "end", iid=item_key, text="", image=chk_img, values=row_vals, tags=(row_tag,))

                self.table_items[item_key] = row_vals

                info = {
                    "order_id": clean_id,
                    "vendor": vendor,
                    "path": None,
                    "ftp_path": ftp_folder,
                    "status": status_text,
                    "files": total_files,
                    "size_bytes": total_size,
                    "is_ftp": True
                }

                self.resolved_orders[item_key] = info

                self.resolved_orders[f"{clean_id}_ftp"] = info

                self.resolved_orders[f"{clean_id}_FTP"] = info

                self.resolved_orders[clean_id] = info

                self.resolved_orders[f"#{clean_id}"] = info

                added_count += 1

            # 3) Neither Dropbox nor FTP
            if not result["has_matches"] and not ftp_folder:

                item_key = f"{clean_id}_notfound"

                for existing_iid in list(self.tree.get_children()):

                    if existing_iid != item_key:

                        e_info = self.resolved_orders.get(existing_iid)

                        e_vals = self.tree.item(existing_iid, "values")

                        e_oid = normalize_order_id(e_info.get("order_id") if e_info else (e_vals[0] if e_vals else ""))

                        e_status = e_info.get("status") if e_info else (e_vals[2] if e_vals and len(e_vals) > 2 else "")

                        if e_oid == clean_id and ("not found" in str(e_status).lower() or str(existing_iid).endswith("_notfound")):

                            self.tree.delete(existing_iid)

                            self.table_items.pop(existing_iid, None)

                            self.resolved_orders.pop(existing_iid, None)

                            self.order_checkboxes.pop(existing_iid, None)

                chk = self.order_checkboxes.get(item_key, "☐")

                chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img

                row_vals = (format_order_id_display(clean_id), "-", "⚠️ Not Found", "0 / 0", "0 B / 0 B", "-", "-", "-", "-", "-")

                if self.tree.exists(item_key):

                    self.tree.item(item_key, text="", image=chk_img, values=row_vals, tags=("row_notfound",))

                else:

                    self.tree.insert("", "end", iid=item_key, text="", image=chk_img, values=row_vals, tags=("row_notfound",))

                self.table_items[item_key] = row_vals

                info = {"order_id": clean_id, "vendor": "-", "path": None, "status": "⚠️ Not Found", "files": 0, "size_bytes": 0}

                self.resolved_orders[item_key] = info

                self.resolved_orders[clean_id] = info

                added_count += 1

        total_cnt = len(self.table_items)

        local_cnt = sum(1 for v in self.table_items.values() if len(v) > 2 and "local" in str(v[2]).lower())

        if hasattr(self, "total_lbl") and self.total_lbl:

            if total_cnt > 0 and local_cnt > 0:

                self.total_lbl.configure(text=f"Total Orders in Dashboard: {total_cnt} ({local_cnt} Local, {total_cnt - local_cnt} Cloud)")

            else:

                self.total_lbl.configure(text=f"Total Orders in Dashboard: {total_cnt}")

        if hasattr(self, "total_progress") and self.total_progress:

            self.total_progress.set(local_cnt / max(total_cnt, 1) if total_cnt > 0 else 0.0)

        self._reorder_table_by_order_group()

        self._update_table_header_metrics()

        self._update_action_cell_overlays()

        self.status_var.set(f"Added/updated {added_count} order item(s) in sync list.")

    def _thread_scan_local_orders(self, base_path, target_vendors):
        kernel32 = ctypes.windll.kernel32 if hasattr(ctypes, "windll") else None
        IGNORE_FILES = {"desktop.ini", ".dropbox", ".dropbox.attr", "thumbs.db"}

        def scan_single_order(entry_path, vendor_name, order_name):
            local_count = 0
            total_files = 0
            local_bytes = 0
            try:
                for root_dir, _, files in os.walk(entry_path):
                    for f in files:
                        if f.lower() in IGNORE_FILES:
                            continue
                        total_files += 1
                        fp = os.path.join(root_dir, f)
                        if kernel32:
                            try:
                                attrs = kernel32.GetFileAttributesW(fp)
                                if attrs != -1 and not (attrs & FILE_ATTRIBUTE_RECALL_ON_DATA_ACCESS) and not (attrs & FILE_ATTRIBUTE_OFFLINE):
                                    local_count += 1
                                    local_bytes += os.path.getsize(fp)
                            except Exception:
                                pass
                        else:
                            try:
                                local_count += 1
                                local_bytes += os.path.getsize(fp)
                            except Exception:
                                pass
            except Exception:
                pass

            if local_count > 0:
                clean_oid = normalize_order_id(order_name)
                return {
                    "order_id": clean_oid,
                    "raw_order_id": order_name,
                    "vendor": vendor_name,
                    "path": entry_path,
                    "local_count": local_count,
                    "total_files": total_files,
                    "local_bytes": local_bytes
                }
            return None

        try:
            tasks = []
            with ThreadPoolExecutor(max_workers=8) as executor:
                for v_name in target_vendors:
                    v_path = os.path.join(base_path, v_name)
                    if not os.path.isdir(v_path):
                        continue
                    try:
                        for entry in os.scandir(v_path):
                            if entry.is_dir():
                                tasks.append(executor.submit(scan_single_order, entry.path, v_name, entry.name))
                    except Exception:
                        pass

                found_items = []
                for fut in as_completed(tasks):
                    try:
                        res = fut.result()
                        if res:
                            found_items.append(res)
                    except Exception:
                        pass

            # Stable, deterministic sorting so items don't jump around randomly
            found_items.sort(key=lambda x: (x.get("vendor", ""), x.get("order_id", "")))
            total_local_bytes = sum(item["local_bytes"] for item in found_items)

            # Attach FTP folder path (if available) in background thread
            if getattr(self, "ftp_enabled", True):
                try:
                    ftp_idx = self.get_ftp_index()
                    for it in found_items:
                        it["ftp_path"] = ftp_idx.get(normalize_order_id(it["order_id"]))
                except Exception:
                    pass

            # Reconcile history.json for scanned vendors so top badge matches disk reality
            try:
                hist = load_history()
                found_keys = {f"{it['order_id']}_{it['vendor']}" for it in found_items}
                found_clean_keys = {f"{normalize_order_id(it['order_id'])}_{it['vendor']}" for it in found_items}
                hist_updated = False
                for h_key, h_item in list(hist.items()):
                    h_vendor = h_item.get("vendor")
                    if h_vendor in target_vendors and h_item.get("status") == "local":
                        h_oid = normalize_order_id(h_item.get("order_id", ""))
                        if h_key not in found_keys and f"{h_oid}_{h_vendor}" not in found_clean_keys:
                            h_item["status"] = "online"
                            h_item["freed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            hist_updated = True
                if hist_updated:
                    save_history(hist)
            except Exception:
                pass

            # Safely dispatch UI population to the Main GUI Thread!
            self.dispatch_ui(lambda: self._apply_scan_local_results(found_items, total_local_bytes))

        except Exception as e:
            err_msg = str(e)
            self.dispatch_ui(lambda: self._handle_scan_local_error(err_msg))

    def _apply_scan_local_results(self, found_items, total_local_bytes):
        """Safely updates UI, Treeview, and metrics on the main GUI thread."""
        try:
            self.tree.delete(*self.tree.get_children())
            self.resolved_orders.clear()
            self.table_items.clear()
            self.order_checkboxes.clear()

            for item in found_items:
                oid = normalize_order_id(item["order_id"])
                vendor = item["vendor"]
                item_key = f"{oid}_{vendor}"
                legacy_key = f"#{oid}_{vendor}"
                if self.tree.exists(legacy_key) and legacy_key != item_key:
                    self.tree.delete(legacy_key)
                    self.table_items.pop(legacy_key, None)
                    self.resolved_orders.pop(legacy_key, None)
                    self.order_checkboxes.pop(legacy_key, None)
                chk = self.order_checkboxes.get(item_key, "☐")
                chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img
                tot_f = item["total_files"]
                tot_b_str = format_bytes(item["local_bytes"])
                ftp_p = item.get("ftp_path")
                orig_disp = "📁 Open" if (ftp_p and os.path.isdir(ftp_p)) else "-"

                row_vals = (
                    format_order_id_display(oid),
                    vendor,
                    "Local",
                    f"{tot_f} / {tot_f}",
                    f"{tot_b_str} / {tot_b_str}",
                    "Local",
                    "Cloud",
                    orig_disp,
                    "📁",
                    "Ps"
                )

                self.table_items[item_key] = row_vals
                self.tree.insert("", "end", iid=item_key, text="", image=chk_img, values=row_vals, tags=("row_local",))

                info = {
                    "order_id": oid,
                    "vendor": vendor,
                    "path": item["path"],
                    "ftp_path": ftp_p,
                    "status": "Local",
                    "files": item["total_files"],
                    "size_bytes": item["local_bytes"]
                }

                self.resolved_orders[item_key] = info
                self.resolved_orders[oid] = info
                self.resolved_orders[f"#{oid}"] = info
                mark_order_history(oid, vendor, item["path"], "local", item["total_files"], item["local_bytes"])

            if hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl:
                self.speed_eta_lbl.configure(text="")

            self.status_var.set(f"Scan complete: Found {len(found_items)} local order(s) taking {format_bytes(total_local_bytes)}.")

            if hasattr(self, "total_lbl") and self.total_lbl:
                self.total_lbl.configure(text=f"Total Orders in Dashboard: {len(found_items)} ({len(found_items)} Local • Ready for QC)")

            if hasattr(self, "total_progress") and self.total_progress:
                self.total_progress.set(1.0 if found_items else 0.0)

            self._reorder_table_by_order_group()
            self._update_leftover_badge()
            self._update_storage_metrics()
            self._update_table_header_metrics()
            self._update_action_cell_overlays()

        finally:
            self._set_controls_running(False)
            self._stop_refresh_animation()

    def _handle_scan_local_error(self, err_msg):
        self._set_controls_running(False)
        self._stop_refresh_animation()
        self.status_var.set(f"Scan error: {err_msg}")
        messagebox.showerror("Scan Error", f"An error occurred while scanning local orders:\n{err_msg}", parent=self)

    def _get_order_info(self, item_id):
        """
        Reliably resolves order metadata (path, order_id, vendor, files, size)
        from memory or filesystem using item_id, row values, and Dropbox root.
        """
        info = self.resolved_orders.get(item_id)
        if not info or not info.get("path") or not os.path.isdir(info.get("path", "")):
            if self.tree.exists(item_id):
                vals = self.tree.item(item_id, "values")
                item_text = self.tree.item(item_id, "text")
                raw_id = str(vals[0]).strip().lstrip("#") if vals and len(vals) > 0 else (item_text.strip().lstrip("#") if item_text else "")
                clean_id = normalize_order_id(raw_id)
                vendor = str(vals[1]).strip() if vals and len(vals) > 1 else ""

                if vendor in ("Original", "FTP") or str(item_id).endswith("_ftp"):
                    ftp_idx = self.get_ftp_index()
                    ftp_p = ftp_idx.get(clean_id)
                    if ftp_p and os.path.isdir(ftp_p):
                        files_raw = str(vals[3]).strip() if len(vals) > 3 else "0"
                        files_cnt = int(files_raw) if files_raw.isdigit() else 0
                        new_info = {
                            "order_id": clean_id,
                            "vendor": "Original",
                            "path": ftp_p,
                            "status": "FTP",
                            "files": files_cnt,
                            "size_bytes": 0,
                            "is_ftp": True
                        }
                        self.resolved_orders[item_id] = new_info
                        self.resolved_orders[f"{clean_id}_ftp"] = new_info
                        self.resolved_orders[f"{clean_id}_FTP"] = new_info
                        return new_info

                item_key = f"{clean_id}_{vendor}"
                alt = (
                    self.resolved_orders.get(item_key)
                    or self.resolved_orders.get(clean_id)
                    or self.resolved_orders.get(f"#{clean_id}")
                    or self.resolved_orders.get(raw_id)
                )
                if alt and alt.get("path") and os.path.isdir(alt["path"]):
                    self.resolved_orders[item_id] = alt
                    return alt

                if vendor and vendor != "-":
                    base_path = self.path_var.get()
                    if base_path and os.path.isdir(base_path):
                        candidates = [
                            os.path.join(base_path, vendor, f"#{clean_id}"),
                            os.path.join(base_path, vendor, clean_id),
                            os.path.join(base_path, vendor, f"#{raw_id}"),
                            os.path.join(base_path, vendor, raw_id)
                        ]
                        for cand in candidates:
                            if os.path.isdir(cand):
                                target_p = resolve_target_folder(cand)
                                files_raw = str(vals[3]).strip() if len(vals) > 3 else "0"
                                if "/" in files_raw:
                                    try:
                                        files_cnt = int(files_raw.split("/")[-1].strip())
                                    except Exception:
                                        files_cnt = 0
                                elif files_raw.isdigit():
                                    files_cnt = int(files_raw)
                                else:
                                    files_cnt = 0
                                new_info = {
                                    "order_id": clean_id,
                                    "vendor": vendor,
                                    "path": target_p,
                                    "status": vals[2] if len(vals) > 2 else "Local",
                                    "files": files_cnt,
                                    "size_bytes": 0
                                }
                                self.resolved_orders[item_id] = new_info
                                self.resolved_orders[item_key] = new_info
                                return new_info
        return info

    def _make_single_order_online(self, item_id):

        info = self._get_order_info(item_id)

        if not info or not info.get("path") or not os.path.isdir(info["path"]):

            messagebox.showwarning("Not Found", "Folder location not found on disk.", parent=self)

            return

        if info.get("is_ftp") or info.get("vendor") == "FTP" or info.get("status") == "FTP":
            return

        folder_path = info["path"]

        order_id = info.get("order_id", "")

        vendor = info.get("vendor", "")

        file_count = info.get("files", 0)

        # 1. Update row immediately to indicate offloading in progress (zero UI freeze)
        chk = self.order_checkboxes.get(item_id, "☐")
        chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img
        cur_row_vals = self.tree.item(item_id, "values") if self.tree.exists(item_id) else ()
        orig_disp = "📁 Open" if info.get("ftp_path") else (str(cur_row_vals[7]) if len(cur_row_vals) > 7 else "-")

        self.tree.item(item_id, text="", image=chk_img, values=(format_order_id_display(order_id), vendor, "⏳ Offloading...", f"0 / {file_count}", "Freeing...", "Local", "⏳ Offloading", orig_disp, "📁", "Ps"), tags=("row_syncing",))

        self.status_var.set(f"☁ Offloading #{order_id} ({vendor}) to Online-Only...")

        if hasattr(self, "total_lbl") and self.total_lbl:

            self.total_lbl.configure(text=f"Offloading #{order_id} ({vendor}) to Online-Only...")

        def _worker():

            try:

                free_up_space_cfapi(folder_path)

                cur_vals = self.tree.item(item_id, "values")

                raw_sz = cur_vals[4] if len(cur_vals) > 4 and cur_vals[4] not in ("Freeing...", "0 B") else format_bytes(info.get("size_bytes", 0))

                tot_sz_str = raw_sz.split(" / ")[-1].strip() if " / " in raw_sz else raw_sz

                file_sz_str = f"0 B / {tot_sz_str}"

                files_str = f"0 / {file_count}"

                new_vals = (format_order_id_display(order_id), vendor, "Dropbox", files_str, file_sz_str, "Local", "Cloud", orig_disp, "📁", "Ps")

                def _on_done():

                    self.tree.item(item_id, text="", image=chk_img, values=new_vals, tags=("row_online",))

                    self.table_items.update({item_id: new_vals})

                    mark_order_history(order_id, vendor, folder_path, "online", file_count, 0)

                    self._apply_row_color_tags()

                    self._update_leftover_badge()

                    self._update_storage_metrics()

                    self._update_table_header_metrics()

                    self._update_action_cell_overlays()

                    tot_cnt = len(self.table_items)

                    loc_cnt = sum(1 for v in self.table_items.values() if len(v) > 2 and "local" in str(v[2]).lower())

                    if hasattr(self, "total_lbl") and self.total_lbl:

                        self.total_lbl.configure(text=f"Total Orders in Dashboard: {tot_cnt} ({loc_cnt} Local, {tot_cnt - loc_cnt} Cloud)")

                    if hasattr(self, "total_progress") and self.total_progress:

                        self.total_progress.set(loc_cnt / max(tot_cnt, 1) if tot_cnt > 0 else 0.0)

                    self.status_var.set(f"☁ Order #{order_id} ({vendor}) is now Online-Only (0 B on disk).")

                self.after(0, _on_done)

                info["status"] = "Dropbox"

                info["size_bytes"] = 0

            except Exception as e:

                self.after(0, lambda: messagebox.showerror("Error", f"Failed to make order online:\n{e}", parent=self))

        threading.Thread(target=_worker, daemon=True).start()

    def _make_single_order_local(self, item_id):

        info = self._get_order_info(item_id)

        if not info or not info.get("path") or not os.path.isdir(info["path"]):

            messagebox.showwarning("Not Found", "Folder location not found on disk.", parent=self)

            return

        if info.get("is_ftp") or info.get("vendor") == "FTP" or info.get("status") == "FTP":
            return

        folder_path = info["path"]

        order_id = normalize_order_id(str(info.get("order_id", "")))

        vendor = info.get("vendor", "")
        cur_row_vals = self.tree.item(item_id, "values") if self.tree.exists(item_id) else ()
        orig_disp = "📁 Open" if info.get("ftp_path") else (str(cur_row_vals[7]) if len(cur_row_vals) > 7 else "-")

        self.stop_requested = False
        self.is_paused = False
        self.pause_event.set()
        self.paused_order_ids.discard(order_id)
        self.stopped_order_ids.discard(order_id)
        self._set_controls_running(True)

        def _worker():

            try:

                chk = self.order_checkboxes.get(item_id, "☐")

                chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img

                file_list, total_size = collect_folder_files(folder_path)

                if order_id in self.order_file_whitelists:

                    allowed = self.order_file_whitelists[order_id]

                    file_list = [fp for fp in file_list if fp in allowed]

                    total_size = sum(os.path.getsize(fp) for fp in file_list if os.path.exists(fp))

                total_files = len(file_list)

                total_sz_str = format_bytes(total_size)

                init_files = f"0 / {total_files}"

                init_size = f"0 B / {total_sz_str}"

                init_row = (format_order_id_display(order_id), vendor, "Syncing 0.0%", init_files, init_size, "⏳ Syncing", "Cloud", orig_disp, "📁", "Ps")
                self.after(0, lambda: [
                    self.tree.item(
                        item_id,
                        text="",
                        image=chk_img,
                        values=init_row,
                        tags=("row_syncing",)
                    ),
                    self._update_action_cell_overlays()
                ])

                self.status_var.set(f"⏳ Syncing order #{order_id} ({vendor})...")

                cmd = f'attrib +P -U "{folder_path}\\*.*" /s & attrib +P -U "{folder_path}" /d'

                subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

                completed_files = 0
                downloaded_bytes = 0
                bytes_lock = threading.Lock()
                last_ui_time = [0.0]
                speed_samples = deque()
                last_speed_time = [0.0]

                def on_chunk(bytes_read):
                    nonlocal downloaded_bytes
                    now = time.time()
                    with bytes_lock:
                        downloaded_bytes = min(downloaded_bytes + bytes_read, total_size)
                        speed_samples.append((now, bytes_read))
                        while speed_samples and (now - speed_samples[0][0]) > 2.5:
                            speed_samples.popleft()
                        if now - last_ui_time[0] < 0.04 and downloaded_bytes < total_size:
                            return
                        last_ui_time[0] = now
                        cur_b = downloaded_bytes
                        cur_f = completed_files
                    pct = (cur_b / max(total_size, 1)) * 100.0
                    if pct > 99.9 and cur_b < total_size:
                        pct = 99.9
                    prog_text = f"Syncing {pct:.1f}%"
                    files_prog = f"{cur_f} / {total_files}"
                    size_prog = f"{format_bytes(cur_b)} / {total_sz_str}"
                    cur_vals = (format_order_id_display(order_id), vendor, prog_text, files_prog, size_prog, "⏳ Syncing", "Cloud", orig_disp, "📁", "Ps")

                    # Calculate Speed and ETA (Point 4)
                    sp_str = ""
                    if now - last_speed_time[0] >= 0.15 or cur_b >= total_size:
                        last_speed_time[0] = now
                        win_dt = max(now - speed_samples[0][0], 0.05) if speed_samples else 1.0
                        win_b = sum(b for _, b in speed_samples)
                        bps = win_b / win_dt
                        rem_b = max(total_size - cur_b, 0)
                        eta_sec = (rem_b / bps) if bps > 0 else 0
                        sp_str = f"⚡ {format_speed(bps)} • ⏳ ETA: {format_eta(eta_sec)}" if bps > 0 else "⚡ Calculating..."

                    self.after(0, lambda r=cur_vals, p=prog_text, f=files_prog, s=size_prog, sp=sp_str: [
                        self.tree.item(
                            item_id,
                            text="",
                            image=chk_img,
                            values=r,
                            tags=("row_syncing",)
                        ),
                        self.table_items.update({item_id: r}),
                        self.status_var.set(f"⚡ Syncing #{order_id} ({f} files • {s} - {p.replace('● ', '')})"),
                        self.speed_eta_lbl.configure(text=sp) if (sp and hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl) else None
                    ])

                workers = min(8, max(total_files, 1))

                if file_list:

                    with ThreadPoolExecutor(max_workers=workers) as executor:
                        pause_fn = lambda cid=order_id: (self.pause_event.wait(), self._wait_if_order_paused(cid))
                        stop_fn = lambda cid=order_id: (self.stop_requested or (cid in getattr(self, "stopped_order_ids", set())))
                        futures = {executor.submit(_hydrate_single_file, fp, on_chunk, pause_fn, stop_fn): fp for fp in file_list}

                        for fut in as_completed(futures):
                            if stop_fn():
                                executor.shutdown(wait=False, cancel_futures=True)
                                break
                            pause_fn()
                            if stop_fn():
                                executor.shutdown(wait=False, cancel_futures=True)
                                break

                            with bytes_lock:
                                completed_files += 1
                                cur_f = completed_files
                                cur_b = downloaded_bytes

                            pct = (cur_b / max(total_size, 1)) * 100.0
                            if pct > 99.9 and completed_files < total_files:
                                pct = 99.9

                            prog_text = f"Syncing {pct:.1f}%"

                            files_prog = f"{cur_f} / {total_files}"

                            size_prog = f"{format_bytes(cur_b)} / {total_sz_str}"

                            cur_vals = (format_order_id_display(order_id), vendor, prog_text, files_prog, size_prog, "⏳ Syncing", "Cloud", orig_disp, "📁", "Ps")

                            self.after(0, lambda r=cur_vals, p=prog_text, f=files_prog, s=size_prog: [
                                self.tree.item(
                                    item_id,
                                    text="",
                                    image=chk_img,
                                    values=r,
                                    tags=("row_syncing",)
                               ),
                                self.table_items.update({item_id: r}),
                                self.status_var.set(f"⚡ Syncing #{order_id} ({f} files • {s} - {p.replace('● ', '')})")
                            ])

                if self.stop_requested or (order_id in getattr(self, "stopped_order_ids", set())):
                    status_text = "⏹ Stopped"
                else:
                    status_text = "Local"

                final_files = f"{completed_files} / {total_files}" if status_text == "⏹ Stopped" else f"{total_files} / {total_files}"

                final_size = f"{format_bytes(downloaded_bytes)} / {total_sz_str}" if status_text == "⏹ Stopped" else f"{total_sz_str} / {total_sz_str}"

                new_vals = (format_order_id_display(order_id), vendor, status_text, final_files, final_size, "Local", "Cloud", orig_disp, "📁", "Ps")

                def _on_local_done():

                    if hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl:
                        self.speed_eta_lbl.configure(text="")

                    row_tag = "row_local" if status_text == "Local" else "row_online"
                    self.tree.item(item_id, text="", image=chk_img, values=new_vals, tags=(row_tag,))

                    self.table_items.update({item_id: new_vals})

                    info["status"] = status_text

                    info["size_bytes"] = total_size if status_text == "Local" else downloaded_bytes

                    info["files"] = len(file_list)

                    if status_text == "Local":
                        mark_order_history(order_id, vendor, folder_path, "local", len(file_list), total_size)

                    self._apply_row_color_tags()

                    self._update_leftover_badge()

                    self._update_storage_metrics()

                    self._update_table_header_metrics()

                    self._update_action_cell_overlays()

                    tot_cnt = len(self.table_items)

                    loc_cnt = sum(1 for v in self.table_items.values() if len(v) > 2 and "local" in str(v[2]).lower())

                    if hasattr(self, "total_lbl") and self.total_lbl:

                        self.total_lbl.configure(text=f"Total Orders in Dashboard: {tot_cnt} ({loc_cnt} Local, {tot_cnt - loc_cnt} Cloud)")

                    if hasattr(self, "total_progress") and self.total_progress:

                        self.total_progress.set(loc_cnt / max(tot_cnt, 1) if tot_cnt > 0 else 0.0)

                    self.status_var.set(f"✅ Order #{order_id} ({vendor}) is now Local ({format_bytes(total_size)}).")

                self.after(0, _on_local_done)

            except Exception as e:

                self.after(0, lambda: messagebox.showerror("Error", f"Failed to hydrate order:\n{e}", parent=self))

            finally:

                self._set_controls_running(False)

        threading.Thread(target=_worker, daemon=True).start()

    def _make_selected_online(self):

        checked_iids = [k for k, v in self.order_checkboxes.items() if v == "☑"]

        selected_iids = list(self.tree.selection())

        target_iids = list(dict.fromkeys(checked_iids + selected_iids))

        if not target_iids:

            messagebox.showinfo("Select Order", "Please select or check one or more orders from the list first.", parent=self)

            return

        self.stop_requested = False
        self.is_paused = False
        self.pause_event.set()
        self.paused_order_ids.clear()
        self.stopped_order_ids.clear()
        self._set_controls_running(True)

        def _worker():

            freed_count = 0

            try:
                for item_id in target_iids:

                    if self.stop_requested:
                        break
                    self.pause_event.wait()
                    if self.stop_requested:
                        break

                    info = self._get_order_info(item_id)

                    if not info or not info.get("path") or not os.path.isdir(info["path"]):

                        continue

                    if info.get("is_ftp") or info.get("vendor") == "FTP" or info.get("status") == "FTP":
                        continue

                    order_id = normalize_order_id(str(info.get("order_id", "")))
                    self._wait_if_order_paused(order_id)
                    if self.stop_requested or (order_id in getattr(self, "stopped_order_ids", set())):
                        continue

                    folder_path = info["path"]

                    vendor = info.get("vendor", "")

                    file_count = info.get("files", 0)

                    chk = self.order_checkboxes.get(item_id, "☐")

                    chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img
                    orig_disp = "📁 Open" if info.get("ftp_path") else "-"

                    self.after(0, lambda iid=item_id, img=chk_img, oid=order_id, v=vendor, fc=file_count, od=orig_disp: self.tree.item(iid, text="", image=img, values=(format_order_id_display(oid), v, "⏳ Offloading...", f"0 / {fc}", "Freeing...", "Local", "⏳ Offloading", od, "📁", "Ps"), tags=("row_syncing",)))

                    try:

                        free_up_space_cfapi(folder_path)

                        status_text = "Dropbox"

                        cur_vals = self.tree.item(item_id, "values")

                        raw_sz = cur_vals[4] if len(cur_vals) > 4 and cur_vals[4] not in ("Freeing...", "0 B") else format_bytes(info.get("size_bytes", 0))

                        tot_sz_str = raw_sz.split(" / ")[-1].strip() if " / " in raw_sz else raw_sz

                        file_sz_str = f"0 B / {tot_sz_str}"

                        files_str = f"0 / {file_count}"

                        new_vals = (format_order_id_display(order_id), vendor, status_text, files_str, file_sz_str, "Local", "Cloud", orig_disp, "📁", "Ps")

                        self.after(0, lambda iid=item_id, img=chk_img, oid=order_id, vals=new_vals: [

                            self.tree.item(iid, text="", image=img, values=vals, tags=("row_online",)),

                            self.table_items.update({iid: vals})

                        ])

                        info["status"] = status_text

                        mark_order_history(order_id, vendor, folder_path, "online", file_count, 0)

                        freed_count += 1

                    except Exception:

                        pass

                def _on_all_freed():

                    self._update_leftover_badge()

                    self._update_storage_metrics()

                    self._update_table_header_metrics()

                    self._apply_row_color_tags()

                    self._update_action_cell_overlays()

                    tot_cnt = len(self.table_items)

                    loc_cnt = sum(1 for v in self.table_items.values() if len(v) > 2 and "local" in str(v[2]).lower())

                    if hasattr(self, "total_lbl") and self.total_lbl:

                        self.total_lbl.configure(text=f"Total Orders in Dashboard: {tot_cnt} ({loc_cnt} Local, {tot_cnt - loc_cnt} Cloud)")

                    if hasattr(self, "total_progress") and self.total_progress:

                        self.total_progress.set(loc_cnt / max(tot_cnt, 1) if tot_cnt > 0 else 0.0)

                    self.status_var.set(f"☁ Made {freed_count} order(s) Online-Only. Disk space freed!")

                self.after(0, _on_all_freed)

            except Exception as e:
                pass
            finally:
                self._set_controls_running(False)

            if self.stop_requested:
                self.after(0, lambda: self.status_var.set(f"⏹ Stopped after freeing {freed_count} order(s)."))
            elif freed_count > 0:

                self.after(0, lambda: messagebox.showinfo("Space Freed", f"Successfully made {freed_count} order(s) Online-Only!\nDisk space has been freed.", parent=self))

        threading.Thread(target=_worker, daemon=True).start()

    def _make_selected_local(self):

        checked_iids = [k for k, v in self.order_checkboxes.items() if v == "☑"]

        selected_iids = list(self.tree.selection())

        target_iids = list(dict.fromkeys(checked_iids + selected_iids))

        if not target_iids:

            messagebox.showinfo("Select Order", "Please select or check one or more orders from the list first.", parent=self)

            return

        for item_id in target_iids:

            self._make_single_order_local(item_id)

    def _make_all_local(self):
        checked_iids = [k for k, v in self.order_checkboxes.items() if v == "☑"]
        selected_iids = list(self.tree.selection()) + list(getattr(self, "_selected_order_ids", []))
        target_iids = [iid for iid in list(dict.fromkeys(checked_iids + selected_iids)) if self.tree.exists(iid)]

        items_to_process = target_iids if target_iids else list(self.tree.get_children())
        if not items_to_process:
            messagebox.showinfo("Dashboard Empty", "No orders in dashboard to make local.", parent=self)
            return

        orders_to_sync = []
        for iid in items_to_process:
            info = self.resolved_orders.get(iid)
            if info and (info.get("is_ftp") or info.get("vendor") in ("Original", "FTP") or info.get("status") == "FTP"):
                continue

            vals = self.tree.item(iid, "values")
            raw_id = str(vals[0]).strip().lstrip("#") if vals and len(vals) > 0 and str(vals[0]).strip() not in ("-", "[ - ]", "") else ""
            if not raw_id:
                info = self.resolved_orders.get(iid)
                if info and info.get("order_id"):
                    raw_id = str(info["order_id"]).strip().lstrip("#")
            if not raw_id:
                item_text = self.tree.item(iid, "text")
                if item_text:
                    raw_id = item_text.strip().lstrip("#")

            if raw_id and raw_id not in orders_to_sync:
                orders_to_sync.append(raw_id)

        if orders_to_sync:
            self._start_make_local_from_list(orders_to_sync)
        else:
            self.status_var.set("No downloadable Dropbox orders in current selection.")

    def _make_all_online(self):

        all_iids = list(self.tree.get_children())

        if not all_iids:

            messagebox.showinfo("Dashboard Empty", "No orders in dashboard to make online.", parent=self)

            return

        confirm = messagebox.askyesno(

            "Make All Online",

            f"Make all {len(all_iids)} orders in the Dashboard Online-Only to free disk space?",

            parent=self

        )

        if not confirm:

            return

        self.stop_requested = False
        self.is_paused = False
        self.pause_event.set()
        self.paused_order_ids.clear()
        self.stopped_order_ids.clear()
        self._set_controls_running(True)

        def _worker():

            freed = 0

            try:
                for iid in all_iids:

                    if self.stop_requested:
                        break
                    self.pause_event.wait()
                    if self.stop_requested:
                        break

                    info = self._get_order_info(iid)

                    if not info or info.get("is_ftp") or info.get("vendor") == "FTP" or info.get("status") == "FTP":
                        continue

                    oid_clean = normalize_order_id(str(info.get("order_id", "")))
                    self._wait_if_order_paused(oid_clean)
                    if self.stop_requested or (oid_clean in getattr(self, "stopped_order_ids", set())):
                        continue

                    if info and info.get("path") and os.path.isdir(info["path"]):

                        chk = self.order_checkboxes.get(iid, "☐")

                        chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img
                        orig_disp = "📁 Open" if info.get("ftp_path") else "-"

                        interim_vals = (format_order_id_display(info.get('order_id')), info.get("vendor"), "⏳ Offloading...", f"0 / {info.get('files', 0)}", "Freeing...", "Local", "⏳ Offloading", orig_disp, "📁", "Ps")
                        self.after(0, lambda i=iid, img=chk_img, iv=interim_vals: self.tree.item(i, text="", image=img, values=iv, tags=("row_syncing",)))

                        try:

                            free_up_space_cfapi(info["path"])

                            cur_vals = self.tree.item(i, "values")

                            raw_sz = cur_vals[4] if len(cur_vals) > 4 and cur_vals[4] not in ("Freeing...", "0 B") else format_bytes(info.get("size_bytes", 0))

                            tot_sz_str = raw_sz.split(" / ")[-1].strip() if " / " in raw_sz else raw_sz

                            file_sz_str = f"0 B / {tot_sz_str}"

                            files_str = f"0 / {info.get('files', 0)}"

                            new_vals = (format_order_id_display(info.get("order_id")), info.get("vendor"), "Dropbox", files_str, file_sz_str, "Local", "Cloud", orig_disp, "📁", "Ps")

                            self.after(0, lambda i=iid, img=chk_img, vals=new_vals: [

                                self.tree.item(i, text="", image=img, values=vals, tags=("row_online",)),

                                self.table_items.update({i: vals})

                            ])

                            info["status"] = "Dropbox"

                            mark_order_history(info.get("order_id"), info.get("vendor"), info["path"], "online", info.get("files", 0), 0)

                            freed += 1

                        except Exception:

                            pass

                def _on_all_freed_batch():

                    self._update_leftover_badge()

                    self._update_storage_metrics()

                    self._update_table_header_metrics()

                    self._apply_row_color_tags()

                    self._update_action_cell_overlays()

                    tot_cnt = len(self.table_items)

                    loc_cnt = sum(1 for v in self.table_items.values() if len(v) > 2 and "local" in str(v[2]).lower())

                    if hasattr(self, "total_lbl") and self.total_lbl:

                        self.total_lbl.configure(text=f"Total Orders in Dashboard: {tot_cnt} ({loc_cnt} Local, {tot_cnt - loc_cnt} Cloud)")

                    if hasattr(self, "total_progress") and self.total_progress:

                        self.total_progress.set(loc_cnt / max(tot_cnt, 1) if tot_cnt > 0 else 0.0)

                    self.status_var.set(f"Made {freed} order(s) Online-Only.")

                self.after(0, _on_all_freed_batch)

            except Exception:
                pass
            finally:
                self._set_controls_running(False)

        threading.Thread(target=_worker, daemon=True).start()

    def _start_make_local_from_list(self, orders):

        if self.is_running:

            return

        base_path = self.path_var.get()

        if not base_path or not os.path.isdir(base_path):

            messagebox.showwarning("Invalid Dropbox Path", "Please configure a valid Dropbox Root path first.", parent=self)

            return

        self.is_running = True

        self.is_paused = False

        self.stop_requested = False

        self.pause_event.set()

        self._set_controls_running(True)

        threading.Thread(target=self._process_make_local, args=(orders,), daemon=True).start()

    def _process_make_local(self, orders):

        base_path = self.path_var.get()

        total_orders = len(orders)

        if hasattr(self, "total_progress") and self.total_progress:

            self.total_progress.set(0.0)

        if hasattr(self, "total_lbl") and self.total_lbl:

            self.total_lbl.configure(text=f"Total Progress: 0% (0 / {total_orders} Orders)")

        selected_v = set(self.selected_vendors) if hasattr(self, "selected_vendors") and self.selected_vendors else None

        self.status_var.set("Indexing vendors for ultra-fast lookup...")

        vendor_index = build_vendor_index(base_path, selected_vendors=selected_v)

        full_vendor_index = None

        success_count = 0

        not_found_count = 0

        batch_speed_samples = deque()
        batch_last_speed_time = [0.0]
        batch_downloaded_bytes = [0]
        batch_lock = threading.Lock()

        for i, order_id in enumerate(orders):

            if self.stop_requested:

                break

            self.pause_event.wait()

            if self.stop_requested:

                break

            clean_id = normalize_order_id(order_id)

            overall_frac = i / max(total_orders, 1)

            pct = overall_frac * 100.0

            if hasattr(self, "total_lbl") and self.total_lbl:

                self.total_lbl.configure(text=f"Total Progress: {pct:.1f}% ({i} / {total_orders} Orders)")

            if hasattr(self, "total_progress") and self.total_progress:

                self.total_progress.set(overall_frac)

            self.status_var.set(f"Processing #{order_id} ({i+1}/{total_orders})...")

            matches = vendor_index.get(clean_id, [])

            if not matches and selected_v and len(selected_v) < len(self.detected_vendors):

                if full_vendor_index is None:

                    full_vendor_index = build_vendor_index(base_path, selected_vendors=None)

                matches = full_vendor_index.get(clean_id, [])

            # Check FTP / Synology NAS independent match
            ftp_folder = None
            if getattr(self, "ftp_enabled", True):
                ftp_idx = self.get_ftp_index()
                ftp_folder = ftp_idx.get(clean_id)
                if ftp_folder and not os.path.isdir(ftp_folder):
                    ftp_folder = None

            nf_key = f"{order_id}_notfound"
            if (matches or ftp_folder) and self.tree.exists(nf_key):
                self.tree.delete(nf_key)
                self.table_items.pop(nf_key, None)
                self.resolved_orders.pop(nf_key, None)

            if matches:
                stale_ftp_key = f"{order_id}_ftp"
                if self.tree.exists(stale_ftp_key):
                    self.after(0, lambda k=stale_ftp_key: (self.tree.delete(k) if self.tree.exists(k) else None))
                    self.table_items.pop(stale_ftp_key, None)
                    self.resolved_orders.pop(stale_ftp_key, None)

            if not matches:
                if ftp_folder:
                    file_list_ftp, total_size_ftp = collect_folder_files(ftp_folder)
                    total_files_ftp = len(file_list_ftp)
                    files_disp_ftp = str(total_files_ftp)
                    disp_size_ftp = format_bytes(total_size_ftp)
                    status_text_ftp = "FTP"
                    row_tag_ftp = "row_ftp"
                    vendor_ftp = "Original"
                    item_key_ftp = f"{order_id}_ftp"

                    chk_ftp = self.order_checkboxes.get(item_key_ftp, "☐")
                    chk_img_ftp = self.chk_checked_img if chk_ftp == "☑" else self.chk_unchecked_img

                    row_vals_ftp = (format_order_id_display(order_id), vendor_ftp, status_text_ftp, files_disp_ftp, disp_size_ftp, "-", "-", "📁 Open", "-", "-")

                    ftp_info = {"order_id": order_id, "vendor": vendor_ftp, "path": None, "ftp_path": ftp_folder, "status": status_text_ftp, "files": total_files_ftp, "size_bytes": total_size_ftp, "is_ftp": True}
                    self.resolved_orders[item_key_ftp] = ftp_info
                    self.resolved_orders[f"{clean_id}_ftp"] = ftp_info
                    self.resolved_orders[f"{clean_id}_FTP"] = ftp_info
                    self.resolved_orders[order_id] = ftp_info
                    self.resolved_orders[clean_id] = ftp_info
                    self.table_items[item_key_ftp] = row_vals_ftp

                    def _insert_ftp_row(k=item_key_ftp, img=chk_img_ftp, vals=row_vals_ftp, tag=row_tag_ftp):
                        if self.tree.exists(k):
                            self.tree.item(k, text="", image=img, values=vals, tags=(tag,))
                        else:
                            self.tree.insert("", "end", iid=k, text="", image=img, values=vals, tags=(tag,))
                        self._reorder_table_by_order_group()
                    self.after(0, _insert_ftp_row)
                else:
                    status_text = "⚠️ Not Found"
                    item_key = f"{order_id}_notfound"
                    chk = self.order_checkboxes.get(item_key, "☐")
                    chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img
                    row_vals = (format_order_id_display(order_id), "-", status_text, "0 / 0", "0 B / 0 B", "-", "-", "-", "-", "-")
                    self.resolved_orders[item_key] = {"order_id": order_id, "vendor": "-", "path": None, "status": status_text, "files": 0, "size_bytes": 0}
                    self.resolved_orders[order_id] = self.resolved_orders[item_key]
                    self.table_items[item_key] = row_vals
                    if self.tree.exists(item_key):
                        self.tree.item(item_key, text="", image=chk_img, values=row_vals, tags=("row_notfound",))
                    else:
                        self.tree.insert("", "end", iid=item_key, text="", image=chk_img, values=row_vals, tags=("row_notfound",))
                    not_found_count += 1
                continue

                for match in matches:

                    if self.stop_requested:

                        break

                    self.pause_event.wait()

                    if self.stop_requested:

                        break

                    vendor = match["vendor"]

                    order_dir = match["order_dir"]

                    folder_path = resolve_target_folder(order_dir)

                    file_list, total_size = collect_folder_files(folder_path)

                    # Check whitelist from OrderReview

                    if clean_id in self.order_file_whitelists:

                        allowed = self.order_file_whitelists[clean_id]

                        file_list = [fp for fp in file_list if fp in allowed]

                        total_size = sum(os.path.getsize(fp) for fp in file_list if os.path.exists(fp))

                    total_files = len(file_list)

                    order_id = normalize_order_id(str(order_id))
                    item_key = f"{order_id}_{vendor}"

                    for existing_iid in list(self.tree.get_children()):
                        if existing_iid != item_key:
                            e_info = self.resolved_orders.get(existing_iid)
                            e_vals = self.tree.item(existing_iid, "values")
                            e_oid = normalize_order_id(e_info.get("order_id") if e_info else (e_vals[0] if e_vals else ""))
                            e_vendor = e_info.get("vendor") if e_info else (e_vals[1] if e_vals and len(e_vals) > 1 else "")
                            if e_oid == order_id and e_vendor == vendor:
                                self.tree.delete(existing_iid)
                                self.table_items.pop(existing_iid, None)
                                self.resolved_orders.pop(existing_iid, None)
                                self.order_checkboxes.pop(existing_iid, None)

                    chk = self.order_checkboxes.get(item_key, "☐")

                    chk_img = self.chk_checked_img if chk == "☑" else self.chk_unchecked_img

                    total_sz_str = format_bytes(total_size)

                    init_files = f"0 / {total_files}"

                    init_size = f"0 B / {total_sz_str}"
                    orig_disp = "📁 Open" if ftp_folder else "-"

                    row_vals = (format_order_id_display(order_id), vendor, "Syncing 0.0%", init_files, init_size, "⏳ Syncing", "Cloud", orig_disp, "📁", "Ps")

                    self.table_items[item_key] = row_vals

                    if self.tree.exists(item_key):

                        self.tree.item(item_key, text="", image=chk_img, values=row_vals, tags=("row_syncing",))

                    else:

                        self.tree.insert("", "end", iid=item_key, text="", image=chk_img, values=row_vals, tags=("row_syncing",))

                    self.tree.see(item_key)
                    self.after(0, self._update_action_cell_overlays)

                    try:

                        cmd = f'attrib +P -U "{folder_path}\\*.*" /s & attrib +P -U "{folder_path}" /d'

                        subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

                        completed_files = 0
                        downloaded_bytes = 0
                        bytes_lock = threading.Lock()
                        last_ui_time = [0.0]

                        def on_chunk(bytes_read):
                            nonlocal downloaded_bytes
                            now = time.time()
                            with batch_lock:
                                batch_downloaded_bytes[0] += bytes_read
                                batch_speed_samples.append((now, bytes_read))
                                while batch_speed_samples and (now - batch_speed_samples[0][0]) > 2.5:
                                    batch_speed_samples.popleft()
                            with bytes_lock:
                                downloaded_bytes = min(downloaded_bytes + bytes_read, total_size)
                                if now - last_ui_time[0] < 0.04 and downloaded_bytes < total_size:
                                    return
                                last_ui_time[0] = now
                                cur_b = downloaded_bytes
                                cur_f = completed_files
                            s_pct = (cur_b / max(total_size, 1)) * 100.0
                            if s_pct > 99.9 and cur_b < total_size:
                                s_pct = 99.9
                            prog_text = f"Syncing {s_pct:.1f}%"
                            files_prog = f"{cur_f} / {total_files}"
                            size_prog = f"{format_bytes(cur_b)} / {total_sz_str}"
                            cur_vals = (format_order_id_display(order_id), vendor, prog_text, files_prog, size_prog, "⏳ Syncing", "Cloud", orig_disp, "📁", "Ps")
                            overall_frac = (i + (cur_b / max(total_size, 1))) / max(total_orders, 1)
                            overall_pct = overall_frac * 100.0

                            # Real-time speed and ETA calculation (Point 4)
                            sp_str = ""
                            if now - batch_last_speed_time[0] >= 0.15 or cur_b >= total_size:
                                batch_last_speed_time[0] = now
                                win_dt = max(now - batch_speed_samples[0][0], 0.05) if batch_speed_samples else 1.0
                                win_b = sum(b for _, b in batch_speed_samples)
                                bps = win_b / win_dt
                                rem_b = max(total_size - cur_b, 0)
                                eta_sec = (rem_b / bps) if bps > 0 else 0
                                sp_str = f"⚡ {format_speed(bps)} • ⏳ ETA: {format_eta(eta_sec)}" if bps > 0 else "⚡ Calculating..."

                            self.after(0, lambda r=cur_vals, p=prog_text, b=size_prog, f=files_prog, pct_val=s_pct, o_pct=overall_pct, o_frac=overall_frac, sp=sp_str: [
                                self.tree.item(item_key, text="", image=chk_img, values=r),
                                self.table_items.update({item_key: r}),
                                self.status_var.set(f"⚡ Hydrating #{order_id} ({f} files • {b} - {pct_val:.1f}%) • Parallel sync active"),
                                self.total_progress.set(o_frac) if hasattr(self, "total_progress") and self.total_progress else None,
                                self.total_lbl.configure(text=f"Total Progress: {o_pct:.1f}% (Order {i+1}/{total_orders} • #{order_id} {pct_val:.1f}%)") if hasattr(self, "total_lbl") and self.total_lbl else None,
                                self.speed_eta_lbl.configure(text=sp) if (sp and hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl) else None
                            ])

                        if file_list:

                            workers = min(8, len(file_list))

                            with ThreadPoolExecutor(max_workers=workers) as executor:

                                pause_fn = lambda cid=clean_id: (self.pause_event.wait(), self._wait_if_order_paused(cid))
                                stop_fn = lambda cid=clean_id: (self.stop_requested or (cid in getattr(self, "stopped_order_ids", set())))
                                futures = {executor.submit(_hydrate_single_file, fp, on_chunk, pause_fn, stop_fn): fp for fp in file_list}

                                for fut in as_completed(futures):
                                    if stop_fn():
                                        executor.shutdown(wait=False, cancel_futures=True)
                                        break
                                    pause_fn()
                                    if stop_fn():
                                        executor.shutdown(wait=False, cancel_futures=True)
                                        break

                                    if self.stop_requested:

                                        executor.shutdown(wait=False, cancel_futures=True)

                                        break

                                    self.pause_event.wait()

                                    if self.stop_requested:

                                        executor.shutdown(wait=False, cancel_futures=True)

                                        break

                                    with bytes_lock:
                                        completed_files += 1
                                        cur_f = completed_files
                                        cur_b = downloaded_bytes

                                    s_pct = (cur_b / max(total_size, 1)) * 100.0
                                    if s_pct > 99.9 and completed_files < total_files:
                                        s_pct = 99.9

                                    prog_text = f"Syncing {s_pct:.1f}%"

                                    files_prog = f"{cur_f} / {total_files}"

                                    size_prog = f"{format_bytes(cur_b)} / {total_sz_str}"

                                    cur_vals = (format_order_id_display(order_id), vendor, prog_text, files_prog, size_prog, "⏳ Syncing", "Cloud", orig_disp, "📁", "Ps")

                                    self.tree.item(item_key, text="", image=chk_img, values=cur_vals, tags=("row_syncing",))
                                    self.table_items.update({item_key: cur_vals})

                                    overall_frac = (i + (cur_b / max(total_size, 1))) / max(total_orders, 1)

                                    overall_pct = overall_frac * 100.0

                                    if hasattr(self, "total_progress") and self.total_progress:

                                        self.total_progress.set(overall_frac)

                                    if hasattr(self, "total_lbl") and self.total_lbl:

                                        self.total_lbl.configure(text=f"Total Progress: {overall_pct:.1f}% (Order {i+1}/{total_orders} • #{order_id} {s_pct:.1f}%)")

                                    self.status_var.set(f"⚡ Hydrating #{order_id} ({files_prog} files • {size_prog} - {s_pct:.1f}%) • Parallel sync active")

                        if self.stop_requested or (clean_id in getattr(self, "stopped_order_ids", set())):
                            status_text = "⏹ Stopped"
                        else:
                            status_text = "Local"

                            success_count += 1

                            mark_order_history(order_id, vendor, folder_path, "local", total_files, total_size)

                    except Exception as e:

                        status_text = f"⚠️ Error: {str(e)[:15]}"

                    final_files = f"{completed_files} / {total_files}" if status_text == "⏹ Stopped" else (f"{total_files} / {total_files}" if "Local" in status_text else f"0 / {total_files}")

                    final_size = f"{format_bytes(downloaded_bytes)} / {total_sz_str}" if status_text == "⏹ Stopped" else (f"{total_sz_str} / {total_sz_str}" if "Local" in status_text else f"0 B / {total_sz_str}")

                    final_vals = (format_order_id_display(order_id), vendor, status_text, final_files, final_size, "Local", "Cloud", orig_disp, "📁", "Ps")

                    self.table_items[item_key] = final_vals

                    self.tree.item(item_key, text="", image=chk_img, values=final_vals, tags=("row_local" if "Local" in status_text else "row_online",))
                    self.after(0, lambda: (self._apply_row_color_tags(), self._update_action_cell_overlays()))

                    order_info = {

                        "order_id": order_id,

                        "vendor": vendor,

                        "path": folder_path,

                        "ftp_path": ftp_folder,

                        "status": status_text,

                        "files": total_files,

                        "size_bytes": total_size

                    }

                    self.resolved_orders[item_key] = order_info

                    self.resolved_orders[order_id] = order_info

                    self.resolved_orders[f"#{order_id}"] = order_info

        if self.stop_requested:

            self.status_var.set("⏹️ Process stopped by user.")

            messagebox.showwarning("Stopped", "Process was stopped by user.", parent=self)

        else:

            if hasattr(self, "total_lbl") and self.total_lbl:

                self.total_lbl.configure(text=f"Total Orders in Dashboard: {total_orders} ({success_count} Local • Ready for QC)")

            if hasattr(self, "total_progress") and self.total_progress:

                self.total_progress.set(1.0)

            self._update_table_header_metrics()

            self.status_var.set(f"Done! {success_count} folders ready locally, {not_found_count} not found.")

            messagebox.showinfo(

                "Batch Complete",

                f"Successfully prepared {success_count} vendor folders locally for QC!\n\n"

                f"Not found: {not_found_count} orders.",

                parent=self

            )

        if hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl:
            self.after(0, lambda: self.speed_eta_lbl.configure(text=""))

        self._set_controls_running(False)

        self.after(0, self._update_leftover_badge)

        self.after(0, self._update_storage_metrics)

    def _update_storage_metrics(self):
        if threading.current_thread() is not threading.main_thread():
            self.after(0, self._update_storage_metrics)
            return

        """Calculates and refreshes live drive free space and local QC orders size."""

        try:

            cur_path = self.path_var.get() if hasattr(self, "path_var") else DEFAULT_DROPBOX_PATH

            d_info = get_drive_space_info(cur_path)

            drive_letter = d_info.get("drive", "C:")

            free_str = d_info.get("free_str", "N/A")

            total_str = d_info.get("total_str", "N/A")

            free_pct = int(d_info.get("free_pct", 0))

            used_pct = int(100 - free_pct)

            if hasattr(self, "drive_metric_lbl"):

                drive_clean = str(drive_letter).rstrip(":")
                self.drive_metric_lbl.config(

                    text=f"Drive {drive_clean}: {free_str} / {total_str} ({free_pct}% free)"

                )

            if hasattr(self, "drive_progress"):

                self.drive_progress["maximum"] = 100

                self.drive_progress["value"] = used_pct

            count, total_bytes, size_str = get_tracked_local_storage_stats()

            if hasattr(self, "local_metric_lbl") and self.local_metric_lbl:

                fg_color = self.theme["danger"] if count > 0 else self.theme["success"]

                try:
                    self.local_metric_lbl.configure(
                        text=f"Local QC Orders: {count} ({size_str} on disk)",
                        text_color=fg_color
                    )
                except Exception:
                    self.local_metric_lbl.config(
                        text=f"Local QC Orders: {count} ({size_str} on disk)"
                    )

        except Exception:

            pass

    def _browse_dropbox_path(self):

        chosen = filedialog.askdirectory(initialdir=self.path_var.get(), title="Select Dropbox Root Folder")

        if chosen:

            self.path_var.set(chosen)

            self.config_data["dropbox_path"] = chosen

            save_config(self.config_data)

            self._scan_vendors()

            self._update_storage_metrics()

    def _clear_input(self):

        self.input_text.delete("1.0", "end")

        self._on_input_text_changed()

    def _paste_clipboard(self):

        try:

            clip = self.clipboard_get()

            self.input_text.insert("end", clip)

            self._on_input_text_changed()

        except Exception:

            pass

    def _parse_order_ids(self):

        raw = self.input_text.get("1.0", "end")

        tokens = re.split(r"[\r\n,;\t\s]+", raw)

        cleaned = []

        raw_non_empty = 0

        for t in tokens:

            t = t.strip()

            if not t:

                continue

            raw_non_empty += 1

            t_clean = re.sub(r"^#\s*", "", t)

            t_clean = re.sub(r"\s*\([^)]*\)", "", t_clean).strip()

            t_clean = re.split(r"[-_]", t_clean)[0].strip()

            if t_clean and t_clean not in cleaned:

                cleaned.append(t_clean)

        return cleaned, raw_non_empty

    def _update_order_count(self):

        unique_orders, total_lines = self._parse_order_ids()

        if hasattr(self, "count_lbl") and self.count_lbl.winfo_exists():
            self.count_lbl.configure(text=f"Unique: {len(unique_orders)}")

    def _on_tree_double_click(self, event):

        row_id = self.tree.identify_row(event.y)

        if row_id:

            self.tree.selection_set(row_id)

            self._open_single_order_folder(row_id)

    def _open_selected_folder(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showinfo("Select Order", "Please select an order from the list first.", parent=self)

            return

        self._open_single_order_folder(selected[0])

    def _open_single_order_folder(self, item_id, target="completed"):

        if not item_id:

            return

        info = self._get_order_info(item_id)
        target_path = None

        if target == "original":
            target_path = info.get("ftp_path") if info else None
            if (not target_path or not os.path.isdir(target_path)) and getattr(self, "ftp_enabled", True):
                clean_id = self._get_clean_order_id(item_id)
                ftp_idx = self.get_ftp_index()
                target_path = ftp_idx.get(clean_id)
        else:
            target_path = info.get("path") if info else None
            if (not target_path or not os.path.isdir(target_path)) and info and info.get("is_ftp") and info.get("ftp_path"):
                target_path = info.get("ftp_path")

        if target_path and os.path.isdir(target_path):

            try:

                os.startfile(target_path)

                order_name = (info.get("order_id") if info else "") or self._get_clean_order_id(item_id)
                label = "Original (FTP)" if target == "original" else "Completed (Dropbox)"
                self.status_var.set(f"📂 Opened {label} folder for order #{order_name}.")

            except Exception as e:

                messagebox.showerror("Error", f"Failed to open folder:\n{e}", parent=self)

        else:

            vals = self.tree.item(item_id, "values")
            order_name = str(vals[0]).strip().lstrip("#") if vals and len(vals) > 0 else (self.tree.item(item_id, "text").strip().lstrip("#") or "selected")

            messagebox.showwarning("Not Found", f"Folder path for order {order_name} is not available on disk.", parent=self)

    def _find_photoshop_exe(self):
        """Locates Adobe Photoshop executable from config, Windows Registry, or Program Files."""
        saved = self.config_data.get("photoshop_path") if hasattr(self, "config_data") else None
        if saved and os.path.isfile(saved):
            return saved

        if os.name == "nt":
            try:
                import winreg
                # Check App Paths first
                try:
                    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\Photoshop.exe") as k:
                        val, _ = winreg.QueryValueEx(k, "")
                        if val and os.path.isfile(val):
                            return val
                except Exception:
                    pass
                # Check Adobe\Photoshop versions sorted newest first
                try:
                    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Adobe\Photoshop") as base_k:
                        sub_names = []
                        idx = 0
                        while True:
                            try:
                                sub_names.append(winreg.EnumKey(base_k, idx))
                                idx += 1
                            except OSError:
                                break
                        for sub in sorted(sub_names, reverse=True):
                            try:
                                with winreg.OpenKey(base_k, sub) as vk:
                                    app_path, _ = winreg.QueryValueEx(vk, "ApplicationPath")
                                    cand = os.path.join(app_path, "Photoshop.exe")
                                    if os.path.isfile(cand):
                                        return cand
                            except Exception:
                                pass
                except Exception:
                    pass
            except Exception:
                pass

            import glob
            patterns = [
                r"C:\Program Files\Adobe\Adobe Photoshop*\Photoshop.exe",
                r"C:\Program Files (x86)\Adobe\Adobe Photoshop*\Photoshop.exe",
            ]
            for pat in patterns:
                matches = sorted(glob.glob(pat), reverse=True)
                for m in matches:
                    if os.path.isfile(m):
                        return m

        chosen = filedialog.askopenfilename(
            title="Select Adobe Photoshop (Photoshop.exe)",
            filetypes=[("Photoshop Executable", "Photoshop.exe"), ("All Executables", "*.exe")],
            parent=self
        )
        if chosen and os.path.isfile(chosen):
            if hasattr(self, "config_data"):
                self.config_data["photoshop_path"] = chosen
                save_config(self.config_data)
            return chosen
        return None

    def _open_order_in_photoshop(self, item_id):
        """Opens image/PSD files from the Completed (Dropbox) order folder directly in Adobe Photoshop."""
        if not item_id:
            return
        info = self._get_order_info(item_id)
        target_path = info.get("path") if info else None
        if not target_path or not os.path.isdir(target_path):
            vals = self.tree.item(item_id, "values")
            order_name = str(vals[0]).strip().lstrip("#") if vals and len(vals) > 0 else "selected"
            messagebox.showwarning("Not Found", f"Completed folder path for order {order_name} is not available.", parent=self)
            return

        ps_exe = self._find_photoshop_exe()
        if not ps_exe:
            return

        PS_EXTS = {
            ".psd", ".psb", ".tif", ".tiff", ".jpg", ".jpeg", ".png",
            ".eps", ".raw", ".cr2", ".cr3", ".nef", ".arw", ".dng", ".webp", ".bmp", ".gif"
        }
        IGNORE_FILES = {"desktop.ini", ".dropbox", ".dropbox.attr", "thumbs.db"}
        all_files, _ = collect_folder_files(target_path)
        ps_files = [
            fp for fp in all_files
            if os.path.basename(fp).lower() not in IGNORE_FILES
            and os.path.splitext(fp)[1].lower() in PS_EXTS
        ]

        if not ps_files:
            messagebox.showinfo("No Image Files", "No supported image/PSD files found in this order folder.", parent=self)
            return

        order_name = (info.get("order_id") if info else "") or self._get_clean_order_id(item_id)
        if len(ps_files) > 10:
            if not messagebox.askyesno(
                "Open in Photoshop",
                f"Order #{order_name} contains {len(ps_files)} image files.\nOpen all {len(ps_files)} files in Adobe Photoshop?",
                parent=self
            ):
                return

        # Check if any files are Online-Only (Dropbox cloud placeholder)
        kernel32 = ctypes.windll.kernel32 if hasattr(ctypes, "windll") else None
        cloud_files = []
        if kernel32:
            for fp in ps_files:
                try:
                    attrs = kernel32.GetFileAttributesW(fp)
                    if attrs != -1 and ((attrs & FILE_ATTRIBUTE_RECALL_ON_DATA_ACCESS) or (attrs & FILE_ATTRIBUTE_OFFLINE)):
                        cloud_files.append(fp)
                except Exception:
                    pass

        if cloud_files:
            self.status_var.set(f"⏳ Downloading {len(cloud_files)} file(s) for #{order_name} before opening in Photoshop...")
            def _hydrate_and_open():
                try:
                    cmd = f'attrib +P -U "{target_path}\\*.*" /s & attrib +P -U "{target_path}" /d'
                    subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    for fp in cloud_files:
                        _hydrate_single_file(fp)
                    subprocess.Popen([ps_exe] + ps_files)
                    self.after(0, lambda: self.status_var.set(f"🎨 Opened {len(ps_files)} file(s) for #{order_name} in Photoshop."))
                except Exception as e:
                    self.after(0, lambda err=e: messagebox.showerror("Photoshop Error", f"Failed to open in Photoshop:\n{err}", parent=self))
            threading.Thread(target=_hydrate_and_open, daemon=True).start()
        else:
            try:
                subprocess.Popen([ps_exe] + ps_files)
                self.status_var.set(f"🎨 Opened {len(ps_files)} file(s) for #{order_name} in Photoshop.")
            except Exception as e:
                messagebox.showerror("Photoshop Error", f"Failed to open in Photoshop:\n{e}", parent=self)

    def _on_tree_right_click(self, event):

        row_id = self.tree.identify_row(event.y)

        if row_id:

            if row_id not in self.tree.selection():

                self.tree.selection_set(row_id)

            self.context_menu.post(event.x_root, event.y_root)

    def _periodic_update_check(self):

        if not getattr(self, "is_running", False):

            check_for_updates(self, silent=True)

        self.after(3600000, self._periodic_update_check)

    def _check_first_launch_whats_new(self):

        cfg = load_config()

        last_seen = cfg.get("last_seen_version")

        if last_seen != CURRENT_VERSION:

            cfg["last_seen_version"] = CURRENT_VERSION

            save_config(cfg)

            WhatsNewDialog(self, CURRENT_VERSION)

    def _start_refresh_animation(self):
        """Starts animated Icon/Refresh-2.gif on refresh_local_btn while refresh/scan runs."""
        if not hasattr(self, "refresh_local_btn") or not self.refresh_local_btn.winfo_exists():
            return
        frames = getattr(self, "_refresh_anim_frames", None)
        if frames is None:
            frames = []
            try:
                gif_path = os.path.join(get_icon_dir(), "Refresh-2.gif")
                if os.path.isfile(gif_path):
                    from PIL import ImageSequence
                    resample = Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS
                    im = Image.open(gif_path)
                    for fr in ImageSequence.Iterator(im):
                        rgba = fr.convert("RGBA").resize((15, 15), resample)
                        frames.append(ctk.CTkImage(light_image=rgba, dark_image=rgba, size=(15, 15)))
            except Exception:
                frames = []
            self._refresh_anim_frames = frames
        self._refresh_animating = True
        self._refresh_anim_idx = 0
        if frames:
            self.refresh_local_btn.configure(image=frames[0], text="")
            if len(frames) > 1:
                self.after(60, self._animate_refresh_btn)

    def _animate_refresh_btn(self):
        if not getattr(self, "_refresh_animating", False):
            return
        if not hasattr(self, "refresh_local_btn") or not self.refresh_local_btn.winfo_exists():
            self._refresh_animating = False
            return
        frames = getattr(self, "_refresh_anim_frames", None)
        if not frames:
            self._refresh_animating = False
            return
        self._refresh_anim_idx = (getattr(self, "_refresh_anim_idx", 0) + 1) % len(frames)
        try:
            self.refresh_local_btn.configure(image=frames[self._refresh_anim_idx], text="")
        except Exception:
            self._refresh_animating = False
            return
        self.after(60, self._animate_refresh_btn)

    def _stop_refresh_animation(self):
        """Stops refresh animation and restores static Icon/Refresh-1.png."""
        self._refresh_animating = False
        if hasattr(self, "refresh_local_btn") and self.refresh_local_btn.winfo_exists():
            icon1 = getattr(self, "_refresh_local_icon", None)
            try:
                self.refresh_local_btn.configure(image=icon1, text="" if icon1 else "↻")
            except Exception:
                pass

    def _scan_local_in_selected_vendors(self):

        if self.is_running:

            messagebox.showinfo("Busy", "A task is currently running. Please wait for it to finish.", parent=self)

            return

        base_path = self.path_var.get()

        if not base_path or not os.path.isdir(base_path):

            messagebox.showwarning("Invalid Dropbox Path", "Please configure a valid Dropbox Root path first.", parent=self)

            return

        target_vendors = list(self.selected_vendors) if (hasattr(self, "selected_vendors") and self.selected_vendors) else list(self.detected_vendors)

        if not target_vendors:

            messagebox.showwarning("No Vendors Selected", "Please select at least one vendor from the Vendors dropdown.", parent=self)

            return

        self._set_controls_running(True)
        self._start_refresh_animation()
        self.status_var.set(f"Scanning local orders across {len(target_vendors)} vendor(s)...")
        threading.Thread(target=self._thread_scan_local_orders, args=(base_path, target_vendors), daemon=True).start()

    def _switch_app_mode(self, mode_value):
        """Switches cleanly between Dropbox Mode and FTP Auto-Download (Tista) Mode."""
        mode_value = str(mode_value or "Dropbox Mode")
        self.config_data["app_mode"] = mode_value
        save_config(self.config_data)
        if mode_value == "FTP Auto-Download":
            if not hasattr(self, "ftp_mode_frame") or not self.ftp_mode_frame.winfo_exists():
                self._build_ftp_mode_panel()
            if hasattr(self, "body_container") and self.body_container.winfo_exists():
                self.body_container.pack_forget()
            self.ftp_mode_frame.pack(side="top", fill="both", expand=True, padx=16, pady=(4, 16))
            self._refresh_tista_ftp_state()
        else:
            if hasattr(self, "ftp_mode_frame") and self.ftp_mode_frame.winfo_exists():
                self.ftp_mode_frame.pack_forget()
            if hasattr(self, "body_container") and self.body_container.winfo_exists():
                self.body_container.pack(side="top", fill="both", expand=True, padx=16, pady=(4, 16))

    def _build_ftp_mode_panel(self):
        """Builds the simple Dropbox -> Shared FTP Completed Files Auto-Copy panel."""
        t = self.theme
        self.ftp_mode_frame = ctk.CTkFrame(
            self,
            fg_color=t["bg_card"],
            corner_radius=12,
            border_width=1,
            border_color=t["border"]
        )

        # Row 1: Destination Shared FTP Root
        top = ctk.CTkFrame(self.ftp_mode_frame, fg_color="transparent")
        top.pack(fill="x", padx=16, pady=(14, 8))

        ctk.CTkLabel(top, text="Shared FTP Folder:", font=("Segoe UI", 10.5, "bold"), text_color=t["text_main"]).pack(side="left", padx=(0, 6))
        default_root = (
            self.config_data.get("tista_download_root")
            or r"Z:\Synology-NAS_1\Dropbox-SSD\Audit_Special\Audit Check\Completed Orders"
        )
        self.tista_root_var = tk.StringVar(value=default_root)
        ctk.CTkEntry(top, textvariable=self.tista_root_var, width=420, height=32).pack(side="left", padx=(0, 6))
        ctk.CTkButton(top, text="Browse", width=72, height=32, command=self._browse_tista_download_root).pack(side="left", padx=(0, 12))

        ctk.CTkButton(top, text="Copy Completed to FTP", width=165, height=32, fg_color=t["primary"], hover_color=t["primary_hover"], font=("Segoe UI", 10.5, "bold"), command=self._start_ftp_copy_from_dropbox).pack(side="right", padx=(6, 0))
        ctk.CTkButton(top, text="Refresh", width=80, height=32, command=self._refresh_tista_ftp_state).pack(side="right")

        # Row 2: Order IDs input + Status
        mid = ctk.CTkFrame(self.ftp_mode_frame, fg_color="transparent")
        mid.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(mid, text="Order IDs (space/comma/line):", font=("Segoe UI", 10, "bold"), text_color=t["text_main"]).pack(side="left", padx=(0, 6))
        self.ftp_order_ids_entry = ctk.CTkEntry(mid, placeholder_text="e.g. 462884, 462885, 462886", width=340, height=30)
        self.ftp_order_ids_entry.pack(side="left", padx=(0, 8))
        ctk.CTkButton(mid, text="Use Left Panel IDs", width=128, height=30, command=self._copy_left_ids_to_ftp_box).pack(side="left", padx=(0, 8))
        ctk.CTkButton(mid, text="Open Selected Folder", width=145, height=30, command=self._open_selected_tista_folder).pack(side="right")

        # Row 2b: Path Monitor DB Read-Only Sync + Auto-Poll
        db_row = ctk.CTkFrame(self.ftp_mode_frame, fg_color="transparent")
        db_row.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(db_row, text="Path Monitor DB (Read-Only):", font=("Segoe UI", 10, "bold"), text_color=t["text_main"]).pack(side="left", padx=(0, 6))
        default_db = self.config_data.get(
            "path_monitor_db",
            r"D:\Audit\Development Test\Path Monitor Dev\data\orders.db",
        )
        self.monitor_db_var = tk.StringVar(value=default_db)
        ctk.CTkEntry(db_row, textvariable=self.monitor_db_var, width=390, height=30).pack(side="left", padx=(0, 6))
        ctk.CTkButton(db_row, text="Browse DB", width=82, height=30, command=self._browse_monitor_db).pack(side="left", padx=(0, 8))
        ctk.CTkButton(
            db_row,
            text="Sync from Monitor DB",
            width=155,
            height=30,
            fg_color=t["success"],
            font=("Segoe UI", 10, "bold"),
            command=self._sync_from_monitor_db,
        ).pack(side="left", padx=(0, 10))
        self.monitor_auto_sync_var = tk.BooleanVar(value=False)
        ctk.CTkSwitch(
            db_row,
            text="Auto-Sync (60s)",
            variable=self.monitor_auto_sync_var,
            command=self._toggle_monitor_auto_sync,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        status_row = ctk.CTkFrame(self.ftp_mode_frame, fg_color="transparent")
        status_row.pack(fill="x", padx=16, pady=(0, 8))
        self.tista_worker_status_lbl = ctk.CTkLabel(
            status_row,
            text="Ready — copies Completed files from Path Dropbox to Shared FTP (skips duplicates).",
            font=("Segoe UI", 10),
            text_color=t["text_muted"]
        )
        self.tista_worker_status_lbl.pack(side="left")

        # Row 3: Live Status Table
        tbl_frame = ctk.CTkFrame(self.ftp_mode_frame, fg_color="transparent")
        tbl_frame.pack(fill="both", expand=True, padx=16, pady=(0, 14))
        cols = ("order_id", "vendor", "status", "files", "size", "updated", "error")
        self.tista_tree = ttk.Treeview(tbl_frame, columns=cols, show="headings", selectmode="browse")
        for col, title, w in (
            ("order_id", "Order ID", 100),
            ("vendor", "Vendor", 170),
            ("status", "Status", 120),
            ("files", "Files Copied", 100),
            ("size", "Total Size", 110),
            ("updated", "Updated", 150),
            ("error", "Note", 240),
        ):
            self.tista_tree.heading(col, text=title, anchor="w")
            self.tista_tree.column(col, width=w, minwidth=60, anchor="w")
        vsb = ttk.Scrollbar(tbl_frame, orient="vertical", command=self.tista_tree.yview)
        self.tista_tree.configure(yscrollcommand=vsb.set)
        self.tista_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

    def _browse_monitor_db(self):
        chosen = filedialog.askopenfilename(
            title="Select Path Monitor orders.db",
            filetypes=[("SQLite DB", "*.db"), ("All files", "*.*")],
            parent=self,
        )
        if chosen:
            self.monitor_db_var.set(chosen)
            self.config_data["path_monitor_db"] = chosen
            save_config(self.config_data)

    def _toggle_monitor_auto_sync(self):
        if getattr(self, "monitor_auto_sync_var", None) and self.monitor_auto_sync_var.get():
            self._sync_from_monitor_db()
            self._schedule_monitor_auto_sync()
        else:
            job = getattr(self, "_monitor_auto_sync_job", None)
            if job:
                try:
                    self.after_cancel(job)
                except Exception:
                    pass
                self._monitor_auto_sync_job = None

    def _schedule_monitor_auto_sync(self):
        job = getattr(self, "_monitor_auto_sync_job", None)
        if job:
            try:
                self.after_cancel(job)
            except Exception:
                pass
        if getattr(self, "monitor_auto_sync_var", None) and self.monitor_auto_sync_var.get():
            self._monitor_auto_sync_job = self.after(60000, self._run_monitor_auto_sync_tick)

    def _run_monitor_auto_sync_tick(self):
        if not (getattr(self, "monitor_auto_sync_var", None) and self.monitor_auto_sync_var.get()):
            return
        self._sync_from_monitor_db(silent=True)
        self._schedule_monitor_auto_sync()

    def _read_fulfilled_ids_from_monitor_db(self, db_path):
        """Reads fulfilled / scheduled_fulfillment order IDs strictly Read-Only from Path Monitor SQLite DB."""
        import sqlite3
        from pathlib import Path
        uri = Path(db_path).resolve().as_uri() + "?mode=ro"
        statuses = ("fulfilled", "fulfillment", "scheduled fulfillment", "scheduled_fulfillment", "scheduled", "completed")
        conn = sqlite3.connect(uri, uri=True, timeout=5)
        try:
            placeholders = ",".join("?" for _ in statuses)
            cur = conn.execute(
                f"SELECT order_id FROM orders WHERE LOWER(status) IN ({placeholders})",
                statuses,
            )
            ids = []
            for (raw_oid,) in cur.fetchall():
                clean = normalize_order_id(str(raw_oid or ""))
                if clean and clean not in ids:
                    ids.append(clean)
            return ids
        finally:
            conn.close()

    def _sync_from_monitor_db(self, silent=False):
        db_path = (self.monitor_db_var.get() or "").strip() if hasattr(self, "monitor_db_var") else ""
        if not db_path or not os.path.isfile(db_path):
            if not silent:
                messagebox.showwarning("DB Not Found", f"Path Monitor orders.db not found:\n{db_path}", parent=self)
            return
        ftp_root = (self.tista_root_var.get() or "").strip()
        if not ftp_root:
            if not silent:
                messagebox.showwarning("Missing Folder", "Please select a Shared FTP Folder first.", parent=self)
            return
        base_path = self.path_var.get() if hasattr(self, "path_var") else self.config_data.get("dropbox_path") or DEFAULT_DROPBOX_PATH
        if not base_path or not os.path.isdir(base_path):
            if not silent:
                messagebox.showwarning("Invalid Dropbox Path", "Please configure a valid Dropbox Root path first.", parent=self)
            return
        self.config_data["path_monitor_db"] = db_path
        self.config_data["tista_download_root"] = ftp_root
        save_config(self.config_data)
        try:
            orders = self._read_fulfilled_ids_from_monitor_db(db_path)
        except Exception as exc:
            if not silent:
                messagebox.showerror("DB Read Error", f"Could not read Path Monitor DB:\n{exc}", parent=self)
            else:
                self.tista_worker_status_lbl.configure(text=f"Monitor DB read error: {exc}")
            return
        if not orders:
            self.tista_worker_status_lbl.configure(text="Monitor DB checked — no fulfilled / scheduled orders found.")
            return
        self.ftp_order_ids_entry.delete(0, "end")
        self.ftp_order_ids_entry.insert(0, ", ".join(orders))
        selected_v = set(self.selected_vendors) if hasattr(self, "selected_vendors") and self.selected_vendors else None
        self.tista_worker_status_lbl.configure(text=f"Synced {len(orders)} order(s) from Monitor DB — copying Completed files to FTP...")
        threading.Thread(
            target=self._thread_copy_completed_to_ftp,
            args=(orders, base_path, selected_v, ftp_root),
            daemon=True,
        ).start()

    def _copy_left_ids_to_ftp_box(self):
        orders, _ = self._parse_order_ids()
        if orders:
            self.ftp_order_ids_entry.delete(0, "end")
            self.ftp_order_ids_entry.insert(0, ", ".join(orders))
        else:
            messagebox.showinfo("No Order IDs", "No Order IDs found in the left panel.", parent=self)

    def _browse_tista_download_root(self):
        chosen = filedialog.askdirectory(initialdir=self.tista_root_var.get() or None, parent=self)
        if chosen:
            self.tista_root_var.set(chosen)
            self.config_data["tista_download_root"] = chosen
            save_config(self.config_data)

    def _start_ftp_copy_from_dropbox(self):
        ftp_root = (self.tista_root_var.get() or "").strip()
        if not ftp_root:
            messagebox.showwarning("Missing Folder", "Please select a Shared FTP Folder first.", parent=self)
            return
        base_path = self.path_var.get() if hasattr(self, "path_var") else self.config_data.get("dropbox_path") or DEFAULT_DROPBOX_PATH
        if not base_path or not os.path.isdir(base_path):
            messagebox.showwarning("Invalid Dropbox Path", "Please configure a valid Dropbox Root path first.", parent=self)
            return
        raw_ids = (self.ftp_order_ids_entry.get() or "").strip()
        if not raw_ids:
            orders, _ = self._parse_order_ids()
        else:
            orders = []
            for tok in re.split(r"[\s,;]+", raw_ids):
                clean = normalize_order_id(tok)
                if clean and clean not in orders:
                    orders.append(clean)
        if not orders:
            messagebox.showwarning("No Order IDs", "Please enter at least one Order ID (or paste them in the left panel).", parent=self)
            return

        self.config_data["tista_download_root"] = ftp_root
        save_config(self.config_data)
        selected_v = set(self.selected_vendors) if hasattr(self, "selected_vendors") and self.selected_vendors else None
        self.tista_worker_status_lbl.configure(text=f"Copying {len(orders)} order(s) from Dropbox to Shared FTP...")
        threading.Thread(
            target=self._thread_copy_completed_to_ftp,
            args=(orders, base_path, selected_v, ftp_root),
            daemon=True,
        ).start()

    def _thread_copy_completed_to_ftp(self, orders, base_path, selected_v, ftp_root):
        IGNORE_FILES = {"desktop.ini", ".dropbox", ".dropbox.attr", "thumbs.db"}
        state_path = os.path.join(ftp_root, "_ordersync_ftp_state.json")
        state = {"orders": {}, "last_run": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        if os.path.isfile(state_path):
            try:
                with open(state_path, "r", encoding="utf-8") as fh:
                    loaded = json.load(fh)
                    if isinstance(loaded, dict):
                        state = loaded
            except Exception:
                pass
        orders_state = state.setdefault("orders", {})
        vendor_index = build_vendor_index(base_path, selected_vendors=selected_v)

        for oid in orders:
            clean_oid = normalize_order_id(oid)
            matches = vendor_index.get(clean_oid, [])
            now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if not matches:
                orders_state[clean_oid] = {
                    "vendors": {
                        "-": {
                            "status": "not_found",
                            "files_copied": 0,
                            "total_bytes": 0,
                            "updated_at": now_str,
                            "note": "Order not found in selected Dropbox vendors",
                        }
                    }
                }
                continue

            o_entry = orders_state.setdefault(clean_oid, {"vendors": {}})
            v_map = o_entry.setdefault("vendors", {})
            for m_item in matches:
                v_name = m_item[0] if isinstance(m_item, (list, tuple)) else m_item.get("vendor", "Unknown")
                order_dir = m_item[1] if isinstance(m_item, (list, tuple)) else m_item.get("path", "")
                if not order_dir or not os.path.isdir(order_dir):
                    continue
                src_dir = resolve_target_folder(order_dir)
                if not src_dir or not os.path.isdir(src_dir):
                    src_dir = order_dir
                dest_dir = os.path.join(ftp_root, clean_oid, v_name)
                os.makedirs(dest_dir, exist_ok=True)
                copied = 0
                skipped = 0
                total_bytes = 0
                err_msg = ""
                try:
                    for r_dir, _, files in os.walk(src_dir):
                        for fn in files:
                            if fn.lower() in IGNORE_FILES:
                                continue
                            src_fp = os.path.join(r_dir, fn)
                            rel = os.path.relpath(src_fp, src_dir)
                            dst_fp = os.path.join(dest_dir, rel)
                            os.makedirs(os.path.dirname(dst_fp), exist_ok=True)
                            try:
                                s_size = os.path.getsize(src_fp)
                            except OSError:
                                s_size = 0
                            if os.path.isfile(dst_fp) and os.path.getsize(dst_fp) == s_size and s_size > 0:
                                skipped += 1
                                total_bytes += s_size
                                continue
                            shutil.copy2(src_fp, dst_fp)
                            copied += 1
                            total_bytes += s_size
                    st_lbl = "completed" if copied > 0 else ("already_exists" if skipped > 0 else "empty")
                    note = f"Copied {copied}, skipped {skipped} existing"
                except Exception as exc:
                    st_lbl = "failed"
                    err_msg = str(exc)
                    note = err_msg
                v_map[v_name] = {
                    "status": st_lbl,
                    "files_copied": copied + skipped,
                    "total_bytes": total_bytes,
                    "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "note": note,
                }
            state["last_run"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            try:
                os.makedirs(ftp_root, exist_ok=True)
                tmp_p = state_path + ".tmp"
                with open(tmp_p, "w", encoding="utf-8") as fh:
                    json.dump(state, fh, indent=2, ensure_ascii=False)
                os.replace(tmp_p, state_path)
            except Exception:
                pass
            self.dispatch_ui(self._refresh_tista_ftp_state)

        self.dispatch_ui(lambda: self.tista_worker_status_lbl.configure(text=f"Done! Synced {len(orders)} order(s) to {ftp_root}"))

    def _save_tista_ftp_config(self):
        self._start_ftp_copy_from_dropbox()

    def _refresh_tista_ftp_state(self):
        if not hasattr(self, "tista_tree") or not self.tista_tree.winfo_exists():
            return
        root = (self.tista_root_var.get() or "").strip()
        state_path = os.path.join(root, "_ordersync_ftp_state.json")
        self.tista_tree.delete(*self.tista_tree.get_children())
        if not os.path.isfile(state_path):
            self.tista_worker_status_lbl.configure(text="Ready — no FTP copy history yet in this folder.")
            return
        try:
            with open(state_path, "r", encoding="utf-8") as fh:
                st = json.load(fh)
            last_run = st.get("last_run") or "-"
            self.tista_worker_status_lbl.configure(text=f"Last Sync: {last_run}  |  Folder: {root}")
            for oid, o_info in (st.get("orders") or {}).items():
                for v_name, v_info in (o_info.get("vendors") or {}).items():
                    self.tista_tree.insert("", "end", values=(
                        f"#{oid}",
                        v_name,
                        v_info.get("status", "pending"),
                        v_info.get("files_copied", 0),
                        format_bytes(v_info.get("total_bytes", 0)),
                        v_info.get("updated_at", ""),
                        v_info.get("note", ""),
                    ))
        except Exception as exc:
            self.tista_worker_status_lbl.configure(text=f"Read error: {exc}")

    def _open_selected_tista_folder(self):
        if not hasattr(self, "tista_tree"):
            return
        sel = self.tista_tree.selection()
        if not sel:
            return
        vals = self.tista_tree.item(sel[0], "values")
        if len(vals) < 2:
            return
        oid = str(vals[0]).lstrip("#")
        vendor = str(vals[1])
        root = (self.tista_root_var.get() or "").strip()
        target = os.path.join(root, oid, vendor)
        if os.path.isdir(target):
            os.startfile(target)
        elif os.path.isdir(os.path.join(root, oid)):
            os.startfile(os.path.join(root, oid))
        else:
            messagebox.showinfo("Folder Not Found", f"Folder does not exist yet:\n{target}", parent=self)

    def _update_leftover_badge(self):
        if threading.current_thread() is not threading.main_thread():
            self.after(0, self._update_leftover_badge)
            return

        tracked = get_tracked_local_orders()

        count = len(tracked)

        t = self.theme

        if hasattr(self, "leftover_btn") and self.leftover_btn.winfo_exists():
            if count > 0:
                self.leftover_btn.configure(
                    text=f"History ({count})",
                    text_color=t["text_main"]
                )
            else:
                self.leftover_btn.configure(
                    text="History",
                    text_color=t["text_main"]
                )

    def _open_history_tracker(self):

        HistoryTrackerDialog(self)

    def _free_orders_in_background(self, orders_to_free, on_done_callback=None):

        def _worker():

            for item in orders_to_free:

                p = item.get("path")

                oid = item.get("order_id")

                vendor = item.get("vendor")

                if p and os.path.isdir(p):

                    try:

                        free_up_space_cfapi(p)

                        mark_order_history(oid, vendor, p, "online", item.get("files", 0), 0)

                    except Exception:

                        pass

            if on_done_callback:

                self.after(0, on_done_callback)

            self.after(0, self._update_leftover_badge)

            self.after(0, self._update_storage_metrics)

        threading.Thread(target=_worker, daemon=True).start()

    def _set_controls_running(self, running):
        if threading.current_thread() is not threading.main_thread():
            self.after(0, lambda: self._set_controls_running(running))
            return

        self.is_running = running

        if running:
            if hasattr(self, "btn_pause") and self.btn_pause.winfo_exists():
                self.btn_pause.configure(state="normal", text="⏸ Pause", fg_color=self.accent_orange)
            if hasattr(self, "btn_stop") and self.btn_stop.winfo_exists():
                self.btn_stop.configure(state="normal")
            if hasattr(self, "btn_make_local_all") and self.btn_make_local_all.winfo_exists():
                self.btn_make_local_all.configure(state="disabled")
            if hasattr(self, "btn_make_online_all") and self.btn_make_online_all.winfo_exists():
                self.btn_make_online_all.configure(state="disabled")
            if hasattr(self, "btn_scan_local") and self.btn_scan_local.winfo_exists():
                self.btn_scan_local.configure(state="disabled")
        else:
            if hasattr(self, "btn_pause") and self.btn_pause.winfo_exists():
                self.btn_pause.configure(state="normal", text="⏸ Pause", fg_color=self.accent_orange)
            if hasattr(self, "btn_stop") and self.btn_stop.winfo_exists():
                self.btn_stop.configure(state="normal")
            if hasattr(self, "btn_make_local_all") and self.btn_make_local_all.winfo_exists():
                self.btn_make_local_all.configure(state="normal")
            if hasattr(self, "btn_make_online_all") and self.btn_make_online_all.winfo_exists():
                self.btn_make_online_all.configure(state="normal")
            if hasattr(self, "btn_scan_local") and self.btn_scan_local.winfo_exists():
                self.btn_scan_local.configure(state="normal")

    def _toggle_pause(self):
        if not self.is_running:
            return

        checked_iids = [k for k, v in self.order_checkboxes.items() if v == "☑"]
        selected_iids = list(self.tree.selection()) + list(getattr(self, "_selected_order_ids", []))
        target_iids = [iid for iid in list(dict.fromkeys(checked_iids + selected_iids)) if self.tree.exists(iid)]

        if target_iids:
            # Selective Pause / Resume for selected order IDs
            selected_oids = {self._get_clean_order_id(iid) for iid in target_iids}
            all_paused = selected_oids.issubset(self.paused_order_ids)
            if all_paused:
                self.paused_order_ids.difference_update(selected_oids)
                if not self.paused_order_ids and not self.is_paused:
                    self.btn_pause.configure(text="⏸ Pause", fg_color=self.accent_orange)
                self.status_var.set(f"▶ Resumed {len(selected_oids)} selected order(s).")
                for iid in target_iids:
                    vals = self.tree.item(iid, "values")
                    if vals and len(vals) > 2 and "paused" in str(vals[2]).lower():
                        new_vals = list(vals)
                        new_vals[2] = "Syncing..."
                        self.tree.item(iid, values=new_vals, tags=("row_syncing",))
            else:
                self.paused_order_ids.update(selected_oids)
                self.btn_pause.configure(text="▶ Resume", fg_color=self.accent_green)
                self.status_var.set(f"⏸ Paused {len(selected_oids)} selected order(s).")
                for iid in target_iids:
                    vals = self.tree.item(iid, "values")
                    if vals and len(vals) > 2 and ("syncing" in str(vals[2]).lower() or "%" in str(vals[2]) or "offloading" in str(vals[2]).lower()):
                        new_vals = list(vals)
                        new_vals[2] = "⏸ Paused"
                        self.tree.item(iid, values=new_vals, tags=("row_syncing",))
            return

        # Global Pause / Resume
        if self.is_paused or self.paused_order_ids:
            self.is_paused = False
            self.paused_order_ids.clear()
            self.pause_event.set()
            self.btn_pause.configure(text="⏸ Pause", fg_color=self.accent_orange)
            if hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl:
                self.speed_eta_lbl.configure(text="⚡ Resuming...")
            for iid in self.tree.get_children():
                vals = self.tree.item(iid, "values")
                if vals and len(vals) > 2 and "paused" in str(vals[2]).lower():
                    new_vals = list(vals)
                    new_vals[2] = "Syncing..."
                    self.tree.item(iid, values=new_vals, tags=("row_syncing",))
            self.status_var.set("Resumed process.")
        else:
            self.is_paused = True
            self.pause_event.clear()
            self.btn_pause.configure(text="▶ Resume", fg_color=self.accent_green)
            if hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl:
                self.speed_eta_lbl.configure(text="⏸ Paused")
            self.status_var.set("Paused by user. Click Resume to continue.")

    def _request_stop(self):
        if not self.is_running:
            return

        checked_iids = [k for k, v in self.order_checkboxes.items() if v == "☑"]
        selected_iids = list(self.tree.selection()) + list(getattr(self, "_selected_order_ids", []))
        target_iids = [iid for iid in list(dict.fromkeys(checked_iids + selected_iids)) if self.tree.exists(iid)]

        if target_iids:
            # Selective Stop for selected order IDs
            selected_oids = {self._get_clean_order_id(iid) for iid in target_iids}
            self.stopped_order_ids.update(selected_oids)
            self.paused_order_ids.difference_update(selected_oids)
            self.status_var.set(f"⏹ Stopped {len(selected_oids)} selected order(s).")
            for iid in target_iids:
                vals = self.tree.item(iid, "values")
                if vals and len(vals) > 2 and ("syncing" in str(vals[2]).lower() or "%" in str(vals[2]) or "paused" in str(vals[2]).lower()):
                    new_vals = list(vals)
                    new_vals[2] = "⏹ Stopped"
                    self.tree.item(iid, values=new_vals, tags=("row_online",))
            return

        # Global Stop
        self.stop_requested = True
        self.paused_order_ids.clear()
        self.stopped_order_ids.clear()
        if self.is_paused:
            self.pause_event.set()
        if hasattr(self, "speed_eta_lbl") and self.speed_eta_lbl:
            self.speed_eta_lbl.configure(text="")
        self.status_var.set("Stopping process, please wait...")

    def _start_make_local(self):

        orders, invalid = self._parse_order_ids()

        if not orders:

            messagebox.showwarning("No Orders", "Please paste or enter at least one Order ID.", parent=self)

            return

        self._start_make_local_from_list(orders)

    def _start_make_online(self):

        self._make_selected_online()

if __name__ == "__main__":

    cleanup_old_executable()

    app = QCBatchLoaderApp()

    app.mainloop()

