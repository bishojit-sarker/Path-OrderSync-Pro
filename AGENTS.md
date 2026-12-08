# AGENTS.md

## Project snapshot
- Windows-only desktop app: **Path OrderSync Pro** (Dropbox QC batch loader/sync tool).
- Single-file Python/Tkinter app: `app.py` (main class `QCBatchLoaderApp(ctk.CTk)`, entrypoint at `if __name__ == "__main__"`).
- Packaged as a standalone PyInstaller exe (`Path_OrderSync_Pro.exe`); legacy `QC_Batch_Loader.exe` is also kept for compatibility.
- No `requirements.txt`/`pyproject.toml` in repo. Runtime deps used by code: `customtkinter`, `Pillow` (`PIL`), stdlib `tkinter`; build uses PyInstaller (`.venv\Scripts\pyinstaller.exe` when present).

## Commands (verified)
- Run app (preferred on this repo): `run_app.bat` (uses `.venv\Scripts\python.exe` if present, else `python`).
- Run directly: `python app.py`.
- Unit tests (unittest, import `app`): `python -m unittest test_v197_features.py` (or `python test_v197_features.py`). Other `test_v19*_features.py` follow same pattern.
- `run_test.bat` runs `test_online.py` — **manual/diagnostic only**. It targets a hardcoded real Dropbox order path and exercises real Windows Cloud Files dehydration; do not run as a generic test.

## Build / release (high side effects)
- `build_app.bat` and `publish_update.bat` both invoke `python publish_release.py`.
- `publish_release.py` is a **full release pipeline**, not a safe local build: kills running `Path_OrderSync_Pro.exe`/`QC_Batch_Loader.exe` from this dir, builds with PyInstaller (`Path_OrderSync_Pro.spec` if present), copies exes to repo root + `versions/`, `git add -A`, commits/pushes, force-pushes tag, and creates/updates GitHub release + uploads assets.
- For local packaging without publishing, run PyInstaller manually (e.g. `pyinstaller Path_OrderSync_Pro.spec --noconfirm`) and avoid `publish_release.py`.

## Release-critical sources
- `app.py` constants: `CURRENT_VERSION`, `UPDATE_CHANNEL` (`"dev"` on Development branch, `"stable"` on main/master; `publish_release.py` rewrites it), `GITHUB_REPO`.
- `publish_release.py` reads version from `app.py` and release notes from `CHANGELOG.md` section `## [<version>]...` (keep changelog version heading in sync).
- PyInstaller spec (`Path_OrderSync_Pro.spec`) bundles `assets/` and `Icon/`; app icon is `assets/app_icon.ico`.

## Runtime/local state (do not commit personal values)
- `config.json` and `history.json` are machine-specific runtime state (Dropbox root, selected vendors, local history). They are gitignored but may exist in the working tree; avoid reverting/overwriting user data.
- Generated/temp: `test_output.log`, `_release_notes_tmp.md`, `dist/`, `build/`, `__pycache__/`, `.venv/`.

## Code/behavior guardrails
- Keep Windows-specific Dropbox Cloud Filter behavior intact: pin/hydrate via `attrib +P -U` (+ read to trigger hydration), unpin/dehydrate via `attrib -P +U`; avoid exclusive file locks.
- `config.json` path is resolved next to the running script/exe (`get_app_dir()`); resource loading must work both frozen (`_MEIPASS`) and source modes (`resource_path`/icon path helpers).
- Long-running sync/file operations run on background threads; preserve UI thread-safety and existing pause/stop controls (`pause_event`, `stop_requested`, per-order pause/stop state).
- Multi-vendor order scan must not stop at the first vendor match (orders can be split across vendors). Preserve selected-vendor filtering semantics.
- Prefer stdlib + existing deps; keep the app portable as a single-script Windows tool unless a change clearly requires more structure.
- `README.md` is long/bilingual product docs; trust `app.py`/scripts for executable behavior.
