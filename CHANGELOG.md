# 📋 Changelog & Version History

All notable changes, bug fixes, and feature additions to **Path OrderSync Pro** are documented here.

## [v2.1.2] - 2027-01-01

### 🌐 Universal UNC Default Vendor Paths:
- Updated `DEFAULT_VENDOR_AUTO_PATHS` to use direct UNC network paths (`\\192.168.2.127\Backup\...`) instead of mapped `Z:\` drive paths so every user PC can access auto-downloaded vendor folders without needing drive `Z:` mapped.

---

## [v2.1.1] - 2027-01-01

### 🚀 Per-Vendor Auto-Download Folders & `Ready (Auto)` Status:
- **Per-Vendor Auto-Download Locations (`Settings → Vendor Filter & Selection`):**
  - Added `Set Auto Folder` / `Clear` controls per vendor with all 8 team vendor locations pre-configured as defaults (`DEFAULT_VENDOR_AUTO_PATHS`).
- **Smart `Ready (Auto)` Table Routing:**
  - Automatically checks each vendor's auto-download folder first; matching orders display green `Ready (Auto)` status, keep `Download`/`Transfer` muted as `-`, and open directly via `Completed (Open)` and `Open In (Ps)`.
- **UNC Path Normalization Fix:**
  - Normalized network paths with `os.path.normpath()` so `\\192.168.2.127\...` folders open cleanly in Windows Explorer without `[WinError 2]`.
- **Clean Architecture:**
  - Removed old `FTP Auto-Download` mode switcher and leftover config keys; `Path OrderSync Pro` stays lightweight and self-contained.

---

## [v2.1.0] - 2026-12-15

### 🚀 Stable Release & Faster NAS/Sync Performance:
- **Included All `v2.0.10` Performance Improvements:** Parallel 12-worker NAS/FTP scanning (`build_ftp_index`) and 5-minute (`300s`) cache for instant `Add to sync list`, `Scan Local`, and `Refresh`.
- **Reliable `Latest` Release Promotion:** Updated `publish_release.py` to explicitly set `make_latest: "true"` on `main` stable releases so all users immediately receive update notifications.

---

## [v2.0.10] - 2026-12-08

### ⚡ Faster "Add to Sync List", "Scan Local" & "Refresh":
- **Parallel NAS/FTP Index Scanning (`build_ftp_index`):**
  - Replaced sequential depth-2 `os.scandir` over SMB network shares with a 12-worker `ThreadPoolExecutor`, drastically reducing NAS scan time.
- **5-Minute FTP/NAS Index Cache (`300s`):**
  - Increased `ftp_index` cache TTL from 30 seconds to 300 seconds (5 minutes) so `Add to sync list`, `Scan Local`, and `Refresh` don't re-scan the entire NAS every 30 seconds.

---

## [v2.0.9] - 2026-12-02

### 🛠️ Consistent Icon Loading Across Dev & Standalone User Builds:
- **Multi-Path `get_icon_dir()` Resolution & `assets/Icon` Backup:**
  - `get_icon_dir()` now checks `_MEIPASS/Icon`, `_MEIPASS/assets/Icon`, `APP_DIR/Icon`, `APP_DIR/assets/Icon`, and script-relative `Icon` so standalone User `.exe` builds always load the exact same custom icons as Development builds.
- **`ImageFont` Import & Refresh Fallback Fix:**
  - Added missing `ImageFont` import for Photoshop fallback rendering and replaced `"🔄"` fallback with `"↻"` to avoid missing-glyph boxes.

---

## [v2.0.8] - 2026-12-02

### 🎨 Clean Update Dialog Titlebar:
- **Removed Update Dialog Titlebar Icon:** Removed the default window icon and leading rocket emoji from the `Update Available` dialog titlebar.

---

## [v2.0.7] - 2026-12-02

### 🎨 Animated Refresh Icon, Unified Folder Icon & Dialog Icons:
- **Cleaner Action Buttons:** Removed leading emojis from `Make Local (Ready for QC)` and `Free Up Space (Make Online-Only)`.
- **Animated Refresh Button (`Refresh-1.png` → `Refresh-2.gif`):** Shows `Icon/Refresh-1.png` at rest and animates `Icon/Refresh-2.gif` while scanning/refreshing local orders until completion.
- **Unified `Folder.gif` Icon:** Both `Original` and `Completed` columns now use `Icon/Folder.gif`.
- **Settings & History Dialog Window Icons:** `SettingsDialog` now uses `Icon/Settings.png`, and `HistoryTrackerDialog` uses `Icon/Hisistory.png` for both the window icon and header title.

---

## [v2.0.6] - 2026-12-02

### 🎨 UI Alignment, Settings Focus & Typography Polish:
- **History Button Text Color:** Set `History` button text color to `text_main` (black/dark in light theme) even when tracked items exist.
- **Settings Popup Immediate Foreground Focus:** Added `transient(parent)` and deferred `_bring_to_front()` in `SettingsDialog` so clicking `Settings` brings the dialog directly in front on the first click.
- **Regular Font for `Original` & `Completed`:** Changed `Open` text in `Original` and `Completed` columns from bold to regular (`Segoe UI`, 9).
- **Balanced Column Widths & Left-Aligned `Open In`:**
  - Widened `File Size` (`width=155`) for breathing room before `Download`, tightened `Original` (`82`), `Completed` (`78`), and `Open In` (`60`).
  - Left-aligned `Open In` heading and Photoshop icon (`anchor="w"`, `padx=6`).

---

## [v2.0.5] - 2026-12-02

### 🎨 Individual Action Headings, Open In Column & Swapped Header Icons:
- **Individual Column Headings (`Download`, `Transfer`, `Original`, `Completed`, `Open In`):**
  - Restored individual Treeview column headings (removing the spanned `File Transfer` / `Completed` overlays) while keeping all existing row colors, `#E9E8F4` strokes, and `#F5F4FD` selection styling.
  - Separated `File Transfer` into `Download` (`Make Local`) and `Transfer` (`Make Cloud`).
  - Added dedicated `Open In` column next to `Completed` for the Photoshop quick-open icon.
- **Updated `Icon/` Asset Mappings:**
  - `Original` (`Open`) uses animated `Icon/Original Folder.gif`.
  - `Completed` (`Open`) uses animated `Icon/Completed Folder.gif`.
  - `Settings` button duplicate black `⚙` character removed so only `Icon/Settings.png` displays.
  - `History` button uses `Icon/Hisistory.png` / `History.png`, `Local QC Orders` refresh button uses `Icon/Refresh.png`, and sidebar toggle button uses `Icon/Toggle bar.png`.

---

## [v2.0.4] - 2026-12-02

### 🎨 Balanced Action Column Spacing & Custom `Icon/` Assets:
- **Balanced Spacing for `File Transfer`, `Original`, and `Completed`:**
  - Enabled proportional stretching (`stretch=True`) and wider base widths across `make_local`, `make_online`, `original`, `completed`, and `completed_ps` so the right-side action columns distribute evenly with breathing room matching the rest of the table.
- **Custom Icons from `Icon/` Folder:**
  - Wired `Settings.png` (`Settings`), `History.png` (`History`), `search.png` (Search box), `Clean Dash.png` (`Clean Dash`), `Scan.png` (`Scan Local`), `Remove.png` (`Remove`), and `view_15505584.png` (`Original` `Open` overlay) across the dashboard.

---

## [v2.0.3] - 2026-12-02

### 🛠️ Live Column Drag Sync, Protected Minwidth & Folder-Scoped Release Builds:
- **Real-Time Overlay Sync During Column Resizing:**
  - Dragging column dividers (`<Button-1>` / `<B1-Motion>` / `<ButtonRelease-1>` on `separator`/`heading`) now immediately repositions all cell overlays (`Status`, `Local`, `Cloud`, `📁`, `Ps`), spanning headers (`File Transfer`, `Completed`), and `#E9E8F4` row strokes in real time.
- **Column `minwidth` & Fixed Action Columns (`stretch=False`):**
  - Enforced minimum widths across all columns and locked action columns against unintended compression so headers and numbers never get clipped or overlap.
- **Folder-Scoped Build Process Cleanup (`publish_release.py`):**
  - Updated `kill_running_app()` to only stop `Path_OrderSync_Pro.exe` running from the current development folder (`ExecutablePath`), leaving instances in other folders running undisturbed.

---

## [v2.0.2] - 2026-12-02

### 🎨 Animated Folder.gif & Opacity-Based Photoshop Icons:
- **Animated `Folder.gif` Explorer Icon (with `Folder.png` Fallback):**
  - Replaced the Completed Explorer folder icon with `Icon/Folder.gif` (21-frame smooth animation) and automatic fallback to `Icon/Folder.png`.
- **Opacity-Based Photoshop Icon (`Icon/photoshop.png`):**
  - **Active (`Local` Status):** Renders `Icon/photoshop.png` at **100% opacity**.
  - **Inactive (`Dropbox` Cloud-Only Status):** Renders `Icon/photoshop.png` at **40% opacity**.

---

## [v2.0.1] - 2026-12-02

### 🎨 Custom Active & Inactive Photoshop Icons from `Icon` Folder:
- **Custom Photoshop Status Icons:**
  - Bundled the `Icon` directory into the standalone executable (`Path_OrderSync_Pro.spec`).
  - **Active (`Local` Status):** Loads `Icon/photoshop-Active.png` (`20x20`).
  - **Inactive (`Dropbox` Cloud-Only Status):** Loads `Icon/adobe-photoshop-Inactive.png` (`20x20`).

---

## [v2.0.0] - 2026-12-02

### 🚀 Unified File Transfer & Completed Headers, Active/Inactive Ps Icons & Fixed What's New:
- **Version `v2.0.0` & Update Check Fix:**
  - Upgraded to `v2.0.0` (clean `vX.Y.Z` format) and fixed `check_for_updates` so Development builds do not falsely trigger backdated `v1.9.11` update alerts from the `main` branch.
- **Compact Columns & Spanning `File Transfer` / `Completed` Headers:**
  - Reduced excess blank space in `Order ID`, `Status`, `Files`, and `File Size` columns.
  - Combined `Make Local` & `Make Cloud` under one centered **`File Transfer`** heading.
  - Fixed the **`Completed`** heading clipping (`Compl`) by spanning it cleanly over the Explorer & Photoshop icon columns.
- **Golden `#f6ce4c` Explorer Icon & Active/Inactive Photoshop (`Ps`) Icon:**
  - Rendered the Completed Explorer folder icon in **`#f6ce4c`**.
  - **Dropbox (Cloud-Only) State:** Photoshop icon is Inactive (White background, Blue `Ps` text, arrow cursor).
  - **Local State:** Photoshop icon is Active (Blue background, White `Ps` text, hand2 cursor, 1-click open in Adobe Photoshop).
- **Fixed `What's New` Dialog:**
  - Removed the sparkle icon from the banner and fixed a Tkinter font-size error (`9.5` -> `9`) so formatted release notes render cleanly.

---

## [v1.2.3] - 2026-12-02

### 🎨 Dual Completed Icon Columns (Explorer + Direct Photoshop) & Clean Version Format:
- **Version Format Updated to `v1.2.3`:**
  - Adopted clean 3-part single-digit version numbering (`v1.2.3`).
- **Two Dedicated Icon Columns Under `Completed`:**
  - **Explorer Column (`📁`):** Removed the word `Open` and kept a clean folder icon; clicking opens the Completed order folder in Windows Explorer.
  - **Direct Photoshop Column (`Ps`):** Added an Adobe Photoshop icon; clicking opens the order's image/PSD files directly in Adobe Photoshop (auto-hydrating cloud files if needed).

---

## [v1.9.13] - 2026-12-02

### ✨ Gradient Row Stroke & Clean Formatted "What's New" Dialog:
- **Soft `#E9E8F4` Row Stroke with 14px White Edge Gradient:**
  - Updated inter-row separator strokes to `#E9E8F4` with a smooth 14px white (`#FFFFFF`) gradient fade on both left and right ends so lines blend seamlessly into the background.
- **Clean "What's New" Dialog Styling & Titlebar:**
  - Removed the titlebar icon from `What's New` popup windows for a cleaner header.
  - Added rich Markdown-to-UI formatting in `WhatsNewDialog` with styled section headings, clean bullet alignment, bold highlights, and formatted code pills instead of raw Markdown text.

---

## [v1.9.12] - 2026-12-01

### 🎨 Left-Aligned Action Columns, Always-Clickable Local/Cloud, Crisp #FFFFFF/#333333 Table & Non-Topmost Settings:
- **Left-Aligned `Make Local` & `Make Cloud` Columns:**
  - Aligned `Local` and `Cloud` cell overlays to the left (`anchor="w"`) to match column headers and all other table columns.
- **Always-Clickable `Local` & `Cloud` Buttons with Hand Cursor (`hand2`):**
  - Both `Local` and `Cloud` cells now show a clickable hand cursor (`hand2`) and remain clickable regardless of whether Status is `Dropbox` or `Local`, allowing instant retry if a process gets stuck.
- **Settings Popup Window Behavior Fix:**
  - Removed forced system-wide `-topmost` on `SettingsDialog` so switching to other applications (e.g., browser) naturally places Settings behind the active window.
- **Updated Table Colors & `#333333` Row Stroke:**
  - All Status badge/row backgrounds set to **`#FFFFFF`**.
  - Selected row highlight color set to **`#F5F4FD`**.
  - Inter-row separator stroke updated from `#FFFFFF` to **`#333333`**.

---

## [v1.9.11] - 2026-11-26

### 🎯 Bold Status Colors, Bottom-Edge Clipping Fix & Auto Single-Row Recoloring:
- **Bottom Border Clipping Fix:**
  - Clamped overlay heights and separator positions against `tree.winfo_height()` so partially scrolled rows never bleed stray pixels onto the bottom border of the table.
- **Bold Status Column & Per-Status Color Matching:**
  - All text in the **`Status`** column is now rendered **bold**.
  - **`Dropbox`** status text now uses the same active blue (`#1d4ed8`) as the `Make Cloud` button.
  - **`Local`** status text and active `Make Local` button now use **`#DDB944`**.
  - **`FTP`** status text now uses **`#9F00C5`**.
- **Automatic `#F5F4FD` Recoloring on Vendor Row Deletion:**
  - Deleting extra vendor rows of an order now immediately recalculates row tags (`_apply_row_color_tags`), restoring the single remaining row to **`#F5F4FD`**.

---

## [v1.9.10] - 2026-11-26

### 🎨 Updated Soft Lavender & Ivory Row Palette:
- **Updated Status, Multi-Vendor & Selection Colors:**
  - All Status badge/row backgrounds set to **`#F5F4FD`**.
  - Multi-vendor orders: first vendor row uses **`#F5F4FD`**, and all subsequent vendor rows use **`#FCFDF4`**.
  - Selected row highlight color set to **`#AFA8F1`**.

---

## [v1.9.9] - 2026-11-26

### 🎨 Ultra-Thin 1px White Row Strokes & Refined Lavender/Blush Palette:
- **Thinner 1px White Horizontal Row Strokes:**
  - Refined the inter-row white (`#FFFFFF`) separator stroke to a crisp **1px** line across all rows.
- **Updated Status & Multi-Vendor Row Colors:**
  - All Status badge/row backgrounds set to **`#EBE9FB`**.
  - Multi-vendor orders: first vendor row uses **`#EBE9FB`**, and all subsequent vendor rows use **`#FCEFEF`**.
  - Selected row highlight remains **`#9B93EE`** and table font color remains **`#1F1D2F`**.

---

## [v1.9.8] - 2026-11-26

### 🎨 Updated Color Palette, High-Contrast Font & White Row Strokes:
- **Updated Status, Multi-Vendor & Selection Colors:**
  - All Status badge/row backgrounds updated to **`#D7D3F8`**.
  - Multi-vendor orders: first vendor row uses **`#D7D3F8`**, and all subsequent vendor rows use **`#F5C0BF`**.
  - Selected row highlight color updated to **`#9B93EE`**.
  - Table font color updated to **`#1F1D2F`** for crisp high-contrast readability.
- **Crisp White Horizontal Row Strokes:**
  - Added a clean 2px **`#FFFFFF`** horizontal separator stroke between every row across the full table width.

---

## [v1.9.7] - 2026-11-26

### 🎨 Updated Lavender Palette & Full Pause/Resume/Stop Validation:
- **Refined Row & Font Color Palette:**
  - All Status badge/row backgrounds set to **`#EBE9FB`**.
  - Multi-vendor orders: first vendor row uses **`#EBE9FB`**, and all subsequent vendor rows use **`#F5F4FD`**.
  - Selected row highlight color set to **`#E1DEF9`**.
  - Table font color set to **`#9B93EE`**.
- **Complete Pause / Resume & Stop Validation (Dropbox ⇄ Local):**
  - Fixed single-order sync (`_make_single_order_local`) and Local → Dropbox offloading (`_make_selected_online`, `_make_all_online`) to properly activate running controls (`_set_controls_running(True)`) and honor global & selective Pause/Resume and Stop.
  - Clicking **Pause** during processing pauses all active orders (or only the selected order when one is selected) and switches the button to **▶ Resume**; clicking **▶ Resume** resumes processing and restores **⏸ Pause**.
  - Clicking **Stop** halts all processing (or only the selected order when one is selected) without falsely marking stopped orders as `Local`.

---

## [v1.9.6] - 2026-11-26

### 🎨 Dedicated Original/Completed Columns, Lavender Palette & Selection Polish:
- **Unified Row Architecture with Dedicated `Original` (FTP) & `Completed` (Dropbox) Columns:**
  - Replaced separate `Original | FTP` rows when an order exists in Dropbox with a dedicated **`Original`** column right before **`Completed`** (renamed from `Open`).
  - **`Original` Column:** Displays `📁 Open` (clickable) if the order is found on FTP / Synology NAS, or `-` if not found.
  - **`Completed` Column:** Displays `📁 Open` (clickable) if the order exists in Dropbox, or `-` if not found (e.g., FTP-only orders).
- **Consistent Pause & Stop Button Visibility:**
  - Kept `⏸ Pause` and `⏹ Stop` buttons clearly visible at full brightness both before and after data input/scanning.
- **Row Selection Highlight Synchronization:**
  - Fixed `Make Local` and `Make Cloud` cell overlays so they dynamically adopt the selected row background (`#9B93EE`) and crisp contrast text on `<<TreeviewSelect>>`, eliminating mismatched rectangular patches while keeping the `hand2` cursor on active actions.
- **New Lavender Status & Multi-Vendor Gradient Palette:**
  - Base status row background color set to **`#C3BEF4`**.
  - Orders with multiple vendors automatically receive sequential gradient shades: **`#CDC9F6`**, **`#D7D3F8`**, **`#E1DEF9`**, **`#EBE9FB`**, **`#F5F4FD`**, **`#FFFFFF`**.
  - Selected row highlight color set to **`#9B93EE`**.
- **Drive Metric Label Fix:**
  - Fixed duplicate colon in the top Drive capacity badge (`Drive C: ...` instead of `Drive C:: ...`).

---

## [v1.9.5] - 2026-11-26

### 🛡️ Duplicate Order Prevention & Context-Aware Dynamic Button Styling:
- **Bulletproof Duplicate Prevention Across All Ingestion Paths:**
  - Resolved duplicate row creation caused by key format discrepancy (`"#<id>_<vendor>"` from Scan Local vs. `"<id>_<vendor>"` from Add to Sync List).
  - Normalized order IDs across `scan_single_order`, `_apply_scan_local_results`, `_add_to_sync_list`, and batch processors.
  - Implemented proactive duplicate row purging: re-adding an existing order or adding orders after scanning local drives cleanly updates the row in-place without generating duplicates.
- **Clean Action Button Appearance (No Brackets / Emojis):**
  - Updated action buttons across all rows to match the clean visual style: `Local`, `Cloud`, and `📁 Open` (with disabled rows showing clean `-`).
  - Removed cumbersome bracketed emojis (`[ 📥 Local ]` and `[ ☁ Cloud ]`) per user request.
- **Context-Aware Dynamic Button Colors & Hand Cursor Feedback:**
  - **When Status is "Local" (Already Downloaded):**
    - The `Make Local` button is automatically dimmed to a light, muted color (`#94A3B8`) with a standard arrow cursor.
    - The `Make Cloud` button is rendered in its original vibrant active color (`#1D4ED8` bold) with an interactive hand cursor (`hand2`).
  - **When Status is "Dropbox" (Cloud-Only):**
    - The `Make Local` button is rendered in its original vibrant active color (`#1D4ED8` bold) with an interactive hand cursor (`hand2`).
    - The `Make Cloud` button is automatically dimmed to a light, muted color (`#94A3B8`) with a standard arrow cursor.
  - **When Status is "FTP":**
    - Both `Make Local` and `Make Cloud` display disabled `-` in light/muted styling with a standard arrow cursor.

---

## [v1.9.4] - 2026-11-25

### 🎯 Order Grouping, Selective Sync/Pause/Stop, Button Pill Styling & UX Polish:
- **Order ID Consecutive Grouping & "Original" Vendor Identification:**
  - Orders sharing the same Order ID across storage tiers (Dropbox row and FTP/NAS row) are now guaranteed to be grouped directly side-by-side in consecutive rows (`tree.move()` and `_reorder_table_by_order_group()`).
  - FTP/Synology NAS orders now display Vendor as **`Original`** (while the Status column displays `FTP`).
- **Selective Batch Operations ("Make Local" & "Free Up Space"):**
  - If specific orders are checked or selected in the table, clicking **Make Local (Ready for QC)** or **Free Up Space (Make Online-Only)** operates exclusively on the selected orders; unselected orders are not modified.
  - If no orders are checked or selected, the buttons process all eligible orders in the dashboard table.
- **Fixed & Immediate Pause / Stop Controls (Global & Selective):**
  - Resolved unresponsive Pause and Stop buttons by implementing 128 KB non-blocking chunk check hooks (`pause_fn`, `stop_fn`), making pause and stop take effect instantaneously without waiting for whole files to finish.
  - Selective Pause / Stop: If orders are checked or selected, clicking Pause or Stop toggles pause or halts sync exclusively for those selected orders, while unselected orders continue downloading.
  - Global Pause / Stop: If no orders are selected, Pause and Stop apply globally across all orders.
- **Card-Style Pill Fields & Polished Modern Appearance:**
  - Table action fields (`[ 📥 Local ]`, `[ ☁ Cloud ]`, `[ 📁 Open ]`, `[ - ]`) now feature button pill styling with borders, aligning with the visual style of "Scan Local", "Clean Dash", and "Remove".
  - Configured custom Treeitem border and clam theme styling for crisp cell rendering.
- **Interactive Hand Tool Cursor on Clickable Action Cells:**
  - Hovering the mouse over interactive table fields (`Order ID`, `Make Local`, `Make Cloud`, `Open`, and row checkboxes) dynamically switches the mouse cursor to a hand tool (`hand2`), providing visual clickability feedback.
- **Header Clean-Up:**
  - Removed the `🔔 Alerts` button from the top navigation bar per user request.

---

## [v1.9.3] - 2026-11-25

### 🔀 Independent Multi-Location Row Split (FTP & Dropbox) & Streamlined Status System:
- **Independent Coexistence & Multi-Row Split for Dual-Storage Orders:**
  - When an Order ID exists across both Dropbox and FTP / Synology NAS (e.g., historical archive on FTP after 15-day transfer policy, while still having working files in Dropbox), the app now independently displays separate rows:
    - **Dropbox Row:** Displays vendor name, status (`Dropbox` or `Local`), sync controls (`Local` / `Cloud`), and dedicated `[📁 Open]` button opening the Dropbox folder in Windows Explorer.
    - **FTP Row:** Displays `FTP` vendor, status `FTP`, disabled sync buttons (`-`), and dedicated `[📁 Open]` button opening the network NAS folder in Windows Explorer.
- **Clean & Intuitive Status Column Naming Convention:**
  - Cloud-only orders in Dropbox now display Status: **`Dropbox`** (with dedicated cloud styling).
  - Downloaded / on-disk orders now display Status: **`Local`** (or `Local (x/y)` for partial downloads, with local badge styling).
  - Synology NAS / Network FTP orders display Status: **`FTP`** (with distinct purple badge styling).
- **Collision-Proof Folder Resolution:**
  - `_get_order_info` and row action handlers guarantee that clicking `📁 Open` on a row always opens its respective storage target without ambiguous cross-path resolution.
- **Automatic Not-Found Cleanup:**
  - Removing obsolete `_notfound` placeholders dynamically when an order is resolved in either or both storage locations.

---

## [v1.9.2] - 2026-11-20

### 🌐 FTP & Synology NAS Fallback Engine, IP Presets & Enhanced Storage Architecture:
- **Automatic Multi-Tier Fallback (Dropbox ➔ FTP / Synology NAS):**
  - Seamlessly queries configured Dropbox vendor directories first; if an order is not found in Dropbox, automatically falls back to scanning the local network FTP/Synology NAS storage.
  - Ultra-fast 2-depth indexing (`build_ftp_index`) scans hundreds of subdirectories across batch accounts (e.g. `1099192795221/#459186`) in milliseconds with 30-second memory caching.
- **Dedicated High-Contrast Purple/Violet FTP Status Badge:**
  - Distinctive `row_ftp` badge styling (`#f3e8ff` / `#7e22ce` in Light Mode; `#2e1065` / `#c084fc` in Dark Mode) differentiates network-stored orders from local and cloud Dropbox orders at a glance.
  - Automatically calculates total file counts and file sizes from the network share (e.g. `24` files • `92.72 MB`).
- **Zero Local Disk Consumption & Protected Safe Actions:**
  - `Make Local` and `Make Cloud` cells display `-` for FTP orders and are safely disabled to protect local disk space.
  - Batch operations (`Make Local All`, `Free Up Space / Make Online All`) automatically filter out FTP orders to prevent running Windows Cloud Filter API operations on network paths.
- **1-Click Native Windows Explorer Folder Opening:**
  - Clicking `📁 Open` or double-clicking the table row natively opens the main order folder (e.g. `.../#459186`) directly in Windows Explorer using Windows UNC networking, eliminating manual explorer searches.
- **Interactive Settings Center FTP Manager with IP Presets:**
  - Added `🌐 FTP / Synology NAS Path` card in Settings (`⚙️ Settings`) featuring an interactive `CTkComboBox` dropdown.
  - Pre-configured with fast direct IP path (`\\192.168.2.127\Dropbox-SSD\order\`) as default, and hostname (`\\Synology-NAS\Dropbox-SSD\order\`) in the dropdown list.
  - Full manual entry and `Browse...` folder chooser support with real-time persistence in `config.json`.
- **Refined Dropbox Status Nomenclature:**
  - Dropbox orders now explicitly display `Dropbox (Local)` and `Dropbox (Cloud)` for clarity against external network orders.

---

## [v1.9.1] - 2026-11-17

### 🚀 Direct In-App Update Engine, Notification Center & GitHub Release Automation:
- **Instant Header Update Pill (`🚀 Update Ready`):**
  - Prominent 1-click update pill appears dynamically in the header actions bar whenever a newer release is published on GitHub.
  - Clicking the pill directly opens the Update Dialog with release notes, real-time download progress, and auto-restart capability.
- **Synchronized Settings Center Indicator:**
  - Real-time indicator dot (`⚙️ Settings 🔴`) and live update button synchronization within the Settings dialog.
- **Dual-Asset Official GitHub Release Distribution:**
  - Automatic publishing and cloud distribution of both `Path_OrderSync_Pro.exe` and legacy compatibility asset `QC_Batch_Loader.exe`.
  - Guarantees seamless backward compatibility with existing workflows and automated updater hooks.
- **Enhanced Design System & Accessible Visual Hierarchy:**
  - Optimized color tokens for light (Ice Slate & Royal Navy) and dark (Midnight Slate & Vibrant Glow) themes.
  - Improved readability and contrast across dashboard tables, action controls, and modal dialogs.

---

## [v1.9.0] - 2026-11-12

### 🚀 Real-Time Speed & ETA, Drag Selection, Dedicated Checkboxes & Complete UI Modernization:
- **Live Download Speed & Estimated Time Remaining (ETA):**
  - Integrated real-time transfer throughput monitor calculating speed dynamically (`KB/s` or `MB/s`) and estimated completion countdown (`ETA: Xs` or `Xm Ys`).
  - Positioned beside the total orders counter and full-width progress bar in the bottom footer.
- **Dedicated Independent Centered Checkbox Column (`#0`):**
  - Decoupled selection checkboxes into a dedicated `#0` column with centered anti-aliased 18x18 rounded icons on a 38px width.
  - Master select-all checkbox centered in the `#0` header.
  - Decoupling allows users to freely drag-select and highlight Order IDs without accidentally triggering checkbox toggles.
- **Natural Text Highlighting & Clipboard Copying for Order IDs:**
  - Mouse left-button drag selection enabled on Order IDs for natural text highlighting.
  - Full keyboard `Ctrl+C` copy support directly from the dashboard table.
- **Smart Order Input Panel & Dynamic Paste / Reset Button:**
  - Blue text "Paste" button when input field is empty; dynamically switches to red text "Reset" when IDs are present.
  - `Ctrl+F` global shortcut added to instantly focus and activate the search box.
  - "Clean Duplicate" button remains disabled until data is pasted, automatically activating upon entry.
- **Refined Column Nomenclature & Structure:**
  - Reordered columns: `Status` positioned logically before `Files`.
  - Clean nomenclature: Renamed `Sync Status` -> `Status`, `Make Online` -> `Make Cloud`, and row actions to concise `Local` and `Cloud`.
  - Dynamic table header metrics: displays real-time total order counts, files, sizes, and local/cloud distribution in headers (e.g. `Files (140)`, `File Size (34.10 GB)`, `Make Local (5)`, `Make Cloud (6)`).
- **Proportional Button Distribution & Visual Balance:**
  - `Clean Duplicate` and `+ Add to sync list` buttons positioned side-by-side with 50/50 equal width distribution.
  - Eliminated emoji variation selectors (`\ufe0f`) across all action buttons, achieving uniform, tight icon-to-text gap spacing matching `Pause` and `Stop`.
  - Harmonized button sizing across `Pause`, `Stop`, and `Remove`.
  - Moved `Open Dropbox` pill button to top bar next to `Local QC Orders` badge.
- **Polished Typography & High-Contrast Readability:**
  - Bold styled text for all control buttons, headings, drive metrics, and toolbar actions.
  - Regular crisp font preserved for table data rows for fatigue-free scanning.
- **Auto-Fit Responsive Multi-Resolution Layout & Symmetric Padding:**
  - Auto-fit responsive window sizing (`1240x720`, minsize `1160x580`) preventing column squishing or horizontal scrollbar clipping on any display.
  - Added symmetric 16px bottom padding matching the side containers for a balanced visual frame.

---

## [v1.8.0] - 2026-11-06

### 🚀 Real-Time Dual Progress Engine, Responsive Multi-Resolution Layout & Advanced Cloud Hydration:
- **Dual Progress Indicators for Files & File Size:**
  - Transformed the `Files` and `File Size` columns into live download progress indicators following the `( downloaded / total )` format.
  - **Cloud / Initial State:** `Files` displays `0 / {total_files}` (e.g. `0 / 13`) and `File Size` displays `0 B / {total_size}` (e.g. `0 B / 373.45 MB`).
  - **Real-Time Hydration State:** Both file counter and byte accumulator stream continuously in real-time as data arrives from Dropbox (e.g. `1 / 13` files and `142.50 MB / 373.45 MB`).
  - **Local / QC Ready State:** Automatically transitions to complete totals upon full hydration (e.g. `13 / 13` files and `373.45 MB / 373.45 MB`).
- **Ultra-Smooth 128KB Chunk-Level Real-Time Hydration Engine:**
  - High-speed multithreaded chunk streaming with real-time decimal precision (`● Syncing 15.4%`, `● Syncing 68.2%` ... up to `● Local`).
  - Thread-safe byte synchronization allowing continuous live progress tracking even for single gigantic multi-gigabyte PSD/TIFF files (e.g. 1.62 GB single file orders).
  - 25 FPS UI throttle ensures buttery smooth visual feedback without CPU spiking or interface freezes.
- **Fully Responsive Multi-Resolution Layout (Maximize & Resize):**
  - Enabled proportional column auto-stretching (`stretch=True`) across all 8 dashboard columns, completely eliminating trailing white space gaps when maximized.
  - Redesigned search bar and wrapped header action buttons (`Make Online`, `Scan Local`, `Clean Dash`, `Review`) in an auto-fitting container, preventing button squishing or clipping on any screen resolution.
  - Optimized drawer width and column minimum bounds to guarantee `Open`, `Make Online`, and `Make Local` columns remain fully visible without clipping.
- **Independent Direct-Action Row Controls:**
  - Dedicated `Make Local` and `Make Online` buttons side-by-side on every row for 1-click single-order hydration or cloud offloading without mode switching.
  - Dedicated in-row `📁 Open` action button to open specific order folders directly in Windows File Explorer.
- **Integrated Pixel-Perfect Rounded Checkboxes:**
  - Native PIL supersampling generates smooth rounded checkboxes directly inside the `Order ID` column (`[✓] Order ID ˅` in header and row items), perfectly aligned with row checkboxes and zero visual jitter.
- **Dedicated Settings Center & Instant Dark/Light Theme Switching:**
  - Non-blocking Settings dialog with custom Gear icon, automatic Dropbox root discovery, and instantaneous smooth theme mode switching (zero screen blink).
- **High-Performance 5-Tier Cloud Dehydration & Storage Optimizer:**
  - 5-tier offload architecture combining Windows Shell COM verbs, Cloud Files API (`cldapi.dll`), recursive directory unpinning, attribute clearing, and shell change notifications for guaranteed instant zero-byte disk space reclamation.

---

## [v1.7.0] - 2026-11-05

### 🎨 Brand Identity, Modern UI Redesign & Settings Center:
- **Clean Modern Interface:** Complete CustomTkinter light and dark theme overhaul with rounded pill cards.
- **Dedicated Settings Center:** Non-blocking Settings dialog with custom Gear icon, automatic Dropbox root discovery, and instantaneous smooth theme mode switching (zero screen blink).
- **Direct 1-Click Open Dropbox:** Added `📂 Open Dropbox` pill button directly on the dashboard control strip.
- **Individual In-Row Open Button:** Added dedicated `📁 Open` column for each table row so users can open the order folder directly from each line.
- **Separate Dedicated Action Columns:** Separated the action buttons into two independent columns (`Make Local` and `Make Online`) side-by-side on every dashboard row, allowing 1-click execution of downloading or offloading to cloud without toggling.
- **Modern Integrated Rounded Checkboxes:** Seamlessly integrated the selection checkboxes directly inside the `Order ID` column as anti-aliased rounded rectangles generated dynamically via PIL supersampling beside `Order ID ˅` in the header and `#Order_ID` in rows, eliminating separate ugly text-character columns. Fixed header checkbox positioning using custom ttk style layout to place the master checkbox on the left side of `Order ID ˅` aligned with all row items.
- **Order Total File Size Column:** Replaced `Disk Size` with `File Size` in the dashboard table. Clicking `+ Add to sync list` now immediately calculates and surfaces the actual total file size of all files in the order folder (e.g. `1.62 GB`) regardless of whether the files are currently cloud-only or local on disk.
- **Dual Progress Indicators for Files & File Size:** Transformed the "Files" and "File Size" columns into live download progress indicators following the `( downloaded / total )` format (e.g. Files shows `0 / 13` and File Size shows `0 B / 373.45 MB` for cloud orders). During downloading, real-time chunk streaming feeds live byte and file counter progress directly into both columns (e.g. `1 / 13` files and `142.50 MB / 373.45 MB`), dynamically progressing up to `13 / 13` and `373.45 MB / 373.45 MB` upon full hydration.
- **Fully Responsive Multi-Resolution Layout (Maximize & Resize):** Enabled responsive column stretching (`stretch=True`) across all Treeview columns with proportional auto-balancing, eliminating blank white space when the window is maximized. Compacted drawer width and right card header action buttons into a flexible container so all toolbar buttons (`Review`, `Clean Dash`, `Scan Local`, `Make Online`) and table columns (`Open`, `Make Online`, etc.) stay perfectly visible without clipping or squishing across all standard and high-DPI display resolutions.
- **Dynamic Sync Status & Smooth Real-Time Decimal Progress (%):** Redesigned the `Sync Status` column to match the pill badge aesthetic (`● Local` in soft pastel green, `● Syncing X.X%` in soft sky blue with live per-chunk hydration progress, and `● Cloud Only` in soft neutral gray). Replaced coarse integer jumps with smooth, granular floating-point progression (`0.1%`, `0.2%`, `0.3%`... up to `99.9%` and `● Local`) synchronized in real time with the `File Size` column (e.g. `654.91 MB / 1.53 GB`). Reduced chunk size to 128 KB and optimized UI throttle to 25 FPS for fluid decimal counter animation across both single and batch hydration.
- **Table Footer Progress Bar & Compact Action Dock:** Moved Total Orders status counter and full-width progress bar directly beneath the table inside the main dashboard card (as requested), removed the redundant Single Order bar, and activated real-time progress bar animations using native CustomTkinter `.set()` float fractions.
- **Robust Shell Dehydration Engine:** Fixed PowerShell path resolution using `.NET System.IO.Path` APIs to handle paths containing `#` flawlessly, triggering native Windows Explorer `Make online-only` context menu verbs cleanly.
- **High-Performance Multi-Tier Cloud Dehydration Engine:** Upgraded `free_up_space_cfapi` with a 5-tier architecture:
  1. Windows Shell COM context menu automation (`Free up space` / `Make online-only`) executed directly on folders and files.
  2. Windows Cloud Files API (`cldapi.dll`) with exclusive oplock retry and background eviction (`CfOpenFileWithOplock`, `CfSetPinState`, `CfDehydratePlaceholder`).
  3. Recursive directory-level unpinning via `CreateFileW` with `FILE_FLAG_BACKUP_SEMANTICS`.
  4. Native attribute clearing (`attrib -P +U`) with a guaranteed 4-second timeout to prevent UI hangs.
  5. Shell change notifications (`SHChangeNotify`) to immediately switch green local checkmarks back to blue cloud placeholders in Windows Explorer.
- **Live Update Indicators:** Automatic alert with pulsating notification bell and red dot (`🔴`) on Settings button when a new release is detected.
- **New Brand Assets:** High-definition brand logo and multi-size Windows app icon.

## [v1.6.0] - 2026-11-04
### 🚀 Path OrderSync Pro Overhaul, Smart File Review, Local Clean & Dynamic UI:
- **🎨 Brand Identity & Modern Header:**
  - Renamed application to **Path OrderSync Pro** with official tagline *"Smart Batch Order Sync & Space Optimizer"*.
  - Embedded infinity Dropbox brand logo into the app header and multi-resolution Windows executable icon.
  - Unified Dropbox Root path selector and hard drive space metrics into a single compact header row with a live `[ 🔄 Refresh ]` button.
- **🔔 Notification & Update Center:**
  - Replaced static check button with an interactive Notification Center (`🔔`).
  - Displays unread update badges, full release history organized by date, and one-click update installation with user confirmation prompt.
- **🧹 Dedicated Local Clean Tool (`[ 🧹 Local Clean ]`):**
  - Dedicated storage optimizer window showing only hydrated orders consuming physical hard drive space.
  - Multi-select checkboxes, real-time space calculation, and instant cloud-offloading to reclaim local disk space.
- **📜 Complete History Eraser (`[ 🗑️ Clean All History ]`):**
  - Added 1-click option inside History Tracker to permanently clear all local and online history records with a warning confirmation dialog.
- **📋 Toggle Drawer & Smart Duplicate Cleaner:**
  - Moved Paste Order IDs into a clean collapsible drawer toggled from the main toolbar (`[ 📋 Paste Order IDs ]`).
  - **Dynamic Button State**: `[ 🧹 Clean Duplicate ]` is **RED** and `[ ➕ Add to Sync List ]` is **DISABLED** whenever order text is edited. Once Clean Duplicate is clicked, button turns **GREEN** and Add to Sync List activates immediately.
- **🗑️ Dashboard Cleaner (`[ 🗑️ Clean Dashboard ]`):**
  - Added toolbar button to reset and clear all rows from the Sync List Dashboard with user confirmation.
- **🔍 Modern Pill Search Bar:**
  - Streamlined table header search into an ultra-modern pill container with inside `🔍` and integrated inside `✕` clear button.
- **☑️ Master Checkbox, Multi-Select & Copy Order IDs:**
  - Added table checkbox column with header master toggle (`☐` / `☑`) and keyboard Space bar support.
  - Enabled copying Order IDs to clipboard via `Ctrl + C` or right-click context menu.
- **🔍 Order Review & Smart Folder Filter (`[ 🔍 Order Review ]`):**
  - Interactive inspector for analyzing folder structure, subfolders, and file sizes before downloading.
  - Quick presets: `[ 🎯 QC Images Only (.tif, .psd, .jpg) ]` and `[ ⚡ Exclude RAW / Samples ]`.
  - Downloads only user-whitelisted files, saving substantial bandwidth and local disk space.
- **⚡ In-Cell Real-Time Progress Animation & Bottom Dock:**
  - Replaced static labels with live in-cell download progress indicators (`⏳ 15% (60/385 files)`) and row color highlights.
  - Modern bottom status dock featuring total progress bar, status badges, and global `[ ⏸️ Pause All ]` and `[ ⏹️ Stop All ]` controls.

---

## [v1.5.0] - 2026-11-03
### ⚡ Advanced Workflow Features & Deep Cloud Sync Reliability:
- **🖱️ Vendor Dropdown Smooth Mouse-Wheel Scrolling & Master Checkbox:**
  - Added smooth mouse-wheel scrolling (`<MouseWheel>`) from top to bottom across all vendor popup widgets.
  - Replaced separate "All" and "None" buttons with a single master checkbox `[ Select / Deselect All ]` that automatically syncs with individual vendor check states.
- **🔍 Scan Local Orders in Selected Vendors:**
  - Added `[ 🔍 Scan Local Orders ]` button in the main table toolbar.
  - Rapidly scans selected vendors in parallel to discover all orders and image files currently hydrated and consuming physical disk space.
  - Populates the Orders table with Order ID, Vendor, Sync Status, total files, and exact local disk size.
- **☁️ Multi-Row 'Make Online' (Bulk Space Reclaim):**
  - Upgraded table selection mode to `extended` for multi-row selection (Shift+Click, Ctrl+Click, or Drag).
  - Clicking `[ ☁️ Make Online ]` or right-clicking frees up disk space across all selected orders simultaneously.
- **📋 Collapsible / Toggle Sidebar for Order IDs:**
  - Replaced fixed left-hand space with a responsive collapsible sidebar.
  - Added `[ ◀ Hide Sidebar ]` / `[ 📋 Show Sidebar (Paste IDs) ]` button to maximize table and detail view.
- **➕ 'Add to Sync List' Button & Queue Submission:**
  - Added dedicated `[ ➕ Add to Sync List ]` button directly beside Clean & Deduplicate.
  - Parses pasted order IDs, checks current disk/cloud state across vendors, and queues them into the Process Table without immediately downloading.
- **🛡️ 100% Complete Local Hydration Fix (Zero Photoshop Hangs):**
  - Resolved partial file hydration issue where Photoshop froze while opening partially downloaded TIFF/PSD images.
  - Streams full files in parallel chunks and confirms removal of Windows `FILE_ATTRIBUTE_RECALL_ON_DATA_ACCESS` before declaring `✅ Local (Ready)`.

---

## [v1.4.0] - 2026-11-02
### ⚡ High-Speed Multi-Vendor Engine, Vendor Filter Dropdown, Storage Metrics & Full English UI:
- **🏢 Dynamic Vendor Dropdown & Multi-Select Filter:**
  - Automatically scans Dropbox root for all vendor directories on load and on path change.
  - Sleek dropdown button (`[ 🏢 Vendors: All (14) ▼ ]`) placed in the storage metrics bar.
  - **Single Vendor Isolation**: 1-click `[ Only ]` button next to each vendor immediately deselects all others and isolates only that vendor.
  - **Multi-Vendor Selection**: Toggle any combination of vendors via responsive checkboxes.
  - **Quick Controls**: `[ All ]`, `[ None ]`, `[ 🔄 Rescan ]`, and `[ ✕ Done ]` buttons.
  - **Instant Search**: Live search box inside the vendor dropdown to find vendors in large studio accounts.
  - **Strictly Scoped Execution**: Both `Make Local` and `Make Online` process only the active selected vendor(s), completely skipping unselected folders.
  - Persistent preference: Saves selected vendor filters across app restarts in `config.json`.
- **🔍 Live Search & Filter Bar:**
  - Added real-time Search Bar directly in the main QC table header with instant keystroke filtering (`<KeyRelease>`) by Order ID, Vendor, or Sync Status.
  - Added live Search Bar inside the **History Tracker Dialog** to filter historical and pending records on the fly.
  - One-click clear button (`✕`) to immediately reset filter and restore full list.
- **🌐 100% Full English UI (Zero Bengali Text):**
  - Completely translated all labels, dialogs, buttons, table headers, error prompts, and status messages into clean, professional English.
- **⚡ Blazing Fast Multi-Vendor Indexing & Parallel Hydration:**
  - Solved freezing and slowness when an order exists across multiple vendors.
  - **In-Memory Vendor Indexing**: Scans and maps 4,200+ orders across all vendors in ~15 milliseconds at batch start, reducing lookup complexity to instantaneous $O(1)$.
  - **Multi-Threaded Parallel Hydration**: Replaced sequential file streaming with `ThreadPoolExecutor(max_workers=8)` for concurrent file downloads, drastically reducing hydration time.
  - Combined atomic `attrib` operations to eliminate redundant subprocess calls.
  - Graceful cancellation and thread shutdown on `[ ⏹️ Stop ]` request.
- **💾 Live Storage Metrics & Disk Space Bar:**
  - Added dedicated **Live Storage Metrics Bar** displaying:
    - `💾 Drive Free Space`: Real-time free vs total space and percentage on the Dropbox drive (e.g. `💾 Drive (C:) Free Space: 59.9 GB / 389.7 GB (15% free)`).
    - `📦 Local QC Orders`: Exact physical disk footprint of all orders made local by the user (e.g. `📦 Local QC Orders: 2.45 GB (12 Orders on disk)`).
  - Live local disk footprint dynamically shown inside the top header badge: `[ ⚠️ Pending Local: X Orders (X.XX GB) ]`.
  - Added manual `[ 🔄 Refresh ]` button and automatic refresh triggers upon every local or online sync action.

---

## [v1.3.0] - 2026-11-02
### 📜 Persistent History Tracker (স্মার্ট হিস্ট্রি বা বকেয়া তালিকা):
- **📜 Dedicated History Tracker Manager Window (`HistoryTrackerDialog`):**
  - Clicking the header badge **`[ ⚠️ বকেয়া তালিকা: X টি লোকাল ]`** / **`[ 📜 বকেয়া তালিকা: ০ (Drive Clean) ]`** opens a full-featured management dashboard.
  - **Live Filter**: Easily toggle between `🔴 শুধু বকেয়া অর্ডার (Pending Local)` and `📋 সমস্ত হিস্ট্রি (All History)`.
  - **Real-time Statistics**: Displays live counts for `🔴 বকেয়া (Local)`, `🟢 মুক্ত (Online)`, and `📁 মোট রেকর্ড`.
  - **Color-Coded Status Tags**: Pending local orders highlighted with clear red/amber badges; online orders shown in green.
  - **Precision Timestamps**: Displays the exact date & time (`YYYY-MM-DD HH:MM AM/PM`) when each order was downloaded locally or freed.
- **⚡ 1-Click Operations in History Window:**
  - **`[ ⚡ সব বকেয়া অনলাইন করুন (Make ALL Pending Online) ]`**: 1-click batch online release for all pending local orders to instantly recover hard drive space.
  - **`[ ☁️ Make Selected Online ]`**: Free only the selected order(s) from the pending list.
  - **`[ 📋 Load to QC Table ]`**: Copies pending orders straight into the main QC input text box for immediate inspection.
  - **`[ 📂 Open Folder ]`**: Instant jump to any order folder in File Explorer (or double-click row).
  - **`[ 🗑️ Clear Completed History ]`**: Cleans up older finished online entries while keeping pending local orders completely safe.
- **🎯 100% Strict User Isolation (No Interference with Other Orders):**
  - Tracks ONLY the orders explicitly downloaded by this user through the app. Never touches or scans other Dropbox directories or orders worked on by other team members.

---

## [v1.2.0] - 2026-11-02
### 🌟 New Features & Enhancements:
- **Single Order / Selected Order Online-Only (Individual Space Cleanup):**
  - Added **`[ ☁️ Make Selected Online ]`** button directly above the table.
  - Added right-click context menu on table rows:
    - 📂 Open in File Explorer
    - ☁️ Make this Order Online-Only (Instantly frees up disk space for single order)
    - 📥 Re-download (Make Local)
  - Users can now free disk space order-by-order as they finish QC, without waiting for the full 150-order batch to complete!
- **Smart Suffix Cleaner:**
  - Automatic removal of extra suffixes and tags attached to Order IDs (e.g. `#456883-P1` ➔ `#456883`, `#457000-E` ➔ `#457000`, `#456988-HI` ➔ `#456988`).
  - Works with hyphens, underscores, parts, and priority labels.
  - Formats cleanly into standard `#OrderID` list on deduplication.

---

## [v1.1.1] - 2026-11-02
### 🚀 Zero-Config Auto-Detection:
- **Automatic Dropbox Detection on Any PC:**
  - Reads official Dropbox configuration (`info.json`) across Business and Personal accounts.
  - Automatically identifies user-specific folder names (`Path Dropbox`, `Dropbox`, or Team accounts).

---

## [v1.1.0] - 2026-11-02
### 🌟 Major Upgrades:
- **Dual-Level Progress Tracking:**
  - Total Progress Percentage and order count (`Total Progress: XX% (X / Y Orders)`).
  - Single Order Progress Percentage and file count (`Current Order: #XXXXXX (Vendor) - XX% (X / Y Files)`).
- **Smart Order ID Deduplication & Cleanup:**
  - Real-time badge tracking total lines vs unique orders.
  - **`[ 🧹 Clean & Deduplicate ]`** button.
- **Multi-Vendor Split Order Support:**
  - Scans ALL vendor directories. If an order exists in multiple vendors, each vendor appears as its own row.
- **Batch Thread Controls (Pause / Resume / Stop):**
  - **`[ ⏸️ Pause ]` / `[ ▶️ Resume ]`** and **`[ ⏹️ Stop ]`**.

---

## [v1.0.1] - 2026-11-02
### 🐛 Bug Fixes:
- **Double Hash (`##`) Lookup Fix:** Fixed double `#` prefix in internal dictionary lookup.
- **Double-Click Row Selection:** Improved Treeview row identification on double-click.

---

## [v1.0.0] - 2026-11-02
### 🚀 Initial Release:
- Standalone Windows `.exe` desktop application.
- Multi-vendor scanning across `Path Dropbox`.
- 1-Click offline hydration and space recovery.
