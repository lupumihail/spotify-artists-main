# Solution Branch - Fully Automated Setup

## Overview

This branch contains the **fully automated solution** where users don't have to manually extract sp_dc cookies or understand authentication. Everything is automated.

### What's New

**Before (Main Branch - Manual):**
```
1. Extract sp_dc from browser DevTools
2. Create .env file manually
3. Paste sp_dc value
4. Run sync script
```

**Now (Solution Branch - Automated):**
```
1. Run setup.ps1 (Windows) or setup.sh (Unix)
2. Automatically extracts sp_dc from browser
3. Creates all required files
4. Optionally runs sync
Done!
```

---

## Files Added

```
├── setup.ps1                        NEW - Windows setup script
├── setup.sh                         NEW - Unix setup script
├── sync.py                          NEW - Simple sync wrapper
├── SOLUTION_AUTOMATED_SETUP.md      NEW - Comprehensive guide
├── SOLUTION_BRANCH_README.md        NEW - This file
└── scripts/
    └── setup_automation.py          NEW - Automation logic
```

---

## Quick Start

### Windows
```powershell
PowerShell -ExecutionPolicy Bypass -File setup.ps1
```

### macOS / Linux
```bash
bash setup.sh
```

### What Happens
1. Automatically searches Chrome, Firefox, Edge for sp_dc
2. Extracts it from browser database
3. Creates .env file with sp_dc
4. Creates sync.py wrapper
5. Creates scheduler scripts
6. Optionally runs first sync
7. You're done!

---

## Key Features

### ✅ Automatic Cookie Extraction
- Reads Chrome SQLite database
- Reads Firefox SQLite database
- Reads Edge SQLite database
- Fallback to manual paste if automated fails

### ✅ Zero Configuration Needed
- No environment variables to set
- No manual .env editing
- No cookie copying/pasting

### ✅ Cross-Platform
- Works on Windows
- Works on macOS
- Works on Linux

### ✅ Easy Sync Command
```bash
python sync.py
```

### ✅ Automatic Scheduling
- Windows: Task Scheduler integration
- Unix: Crontab integration

---

## Comparison

| Step | Manual (Main) | Automated (Solution) |
|------|---------------|----------------------|
| 1. Extract sp_dc | 10 min (DevTools) | Automatic |
| 2. Create .env | 3 min (manual) | Automatic |
| 3. Paste sp_dc | 1 min | Automatic |
| 4. Run sync | 1 min | 1 min |
| **Total** | **~15 min** | **~2 min** |

---

## Usage Examples

### First Time Setup
```bash
$ PowerShell -ExecutionPolicy Bypass -File setup.ps1

================================================================
SPOTIFY ARTISTS DASHBOARD - AUTOMATED SETUP
================================================================

Project root: C:\Users\user\Desktop\spotify-artists-main

Searching for Spotify session cookie (sp_dc)...

[OK] Found sp_dc in Chrome cookies
[OK] Got sp_dc cookie!
  Value: AQCx5nZ9L8xQ...XXXX

[OK] Created .env file
[OK] Created sync wrapper
[OK] Created Windows scheduler script

================================================================
[OK] SETUP COMPLETE!
================================================================

NEXT STEPS:
1. Run first sync:
   python C:\...\sync.py

2. View dashboard:
   http://localhost:3000

3. Schedule daily syncs:
   PowerShell -ExecutionPolicy Bypass -File schedule_sync.ps1

Run first sync now? (y/n): y

[OK] SYNC COMPLETE - Dashboard updated!
View at: http://localhost:3000
```

### Regular Syncing
```bash
$ python sync.py

======================================================================
SPOTIFY ARTISTS SYNC
======================================================================

2026-08-06 12:30:45 - INFO - Loaded 178420 city entries
[+] Got new token (expires in 3600 min)
[OK] Fetching Bruno Mars...
(... fetching all artists ...)
[OK] SYNC COMPLETE - Dashboard updated!
View at: http://localhost:3000
```

---

## Technical Details

### How Automation Works

#### 1. **Browser Detection**
- Detects Windows, macOS, or Linux
- Looks for Chrome, Firefox, Edge installations

#### 2. **Cookie Extraction**
- Finds browser's Cookies database (SQLite)
- Temporarily copies it (browser locks original)
- Queries for `sp_dc` cookie
- Deletes temporary copy
- Returns sp_dc value

#### 3. **Environment Setup**
- Creates `scripts/.env` with `SP_DC=...`
- Creates `sync.py` wrapper
- Creates scheduler scripts

#### 4. **Database Locations**

**Windows:**
- Chrome: `%APPDATA%\Google\Chrome\User Data\Default\Cookies`
- Firefox: `%APPDATA%\Mozilla\Firefox\Profiles\*\cookies.sqlite`
- Edge: `%APPDATA%\Microsoft\Edge\User Data\Default\Cookies`

**macOS:**
- Chrome: `~/Library/Application Support/Google/Chrome/Default/Cookies`
- Firefox: `~/Library/Application Support/Firefox/Profiles/*/cookies.sqlite`

**Linux:**
- Chrome: `~/.config/google-chrome/Default/Cookies`
- Firefox: `~/.mozilla/firefox/*/cookies.sqlite`

---

## Fallback Behavior

### If Automatic Extraction Fails
```
Could not automatically find sp_dc cookie

MANUAL OPTION:
1. Open: https://open.spotify.com
2. Log in if needed
3. Press: F12 (DevTools)
4. Go to: Application > Cookies
5. Find: 'sp_dc' cookie
6. Copy: The entire value

Paste your sp_dc value here: [USER PASTES VALUE]
```

This makes setup work even if automatic extraction fails!

---

## For Different Use Cases

### Use Case 1: Personal Use
```bash
# One-time setup
PowerShell -ExecutionPolicy Bypass -File setup.ps1

# Run manually when needed
python sync.py
```

### Use Case 2: Automated Daily Updates
```bash
# Setup once
PowerShell -ExecutionPolicy Bypass -File setup.ps1

# Schedule daily (Windows)
PowerShell -ExecutionPolicy Bypass -File schedule_sync.ps1

# Now dashboard always has fresh data!
```

### Use Case 3: Team/Shared Machine
```bash
# Admin runs setup once per machine
PowerShell -ExecutionPolicy Bypass -File setup.ps1

# Everyone can use:
python sync.py
# or
http://localhost:3000 (dashboard)
```

---

## Architecture

```
setup.ps1 / setup.sh
    |
    v
setup_automation.py
    |
    +-- find_spotify_cookie_in_browsers()
    |       |
    |       +-- find_spotify_cookie_windows()
    |       |       |
    |       |       +-- extract_cookie_from_chrome_db()
    |       |       +-- extract_cookie_from_firefox_db()
    |       |       +-- extract_cookie_from_edge_db()
    |       |
    |       +-- find_spotify_cookie_mac()
    |       +-- find_spotify_cookie_linux()
    |
    +-- create_env_file()
    |
    +-- create_wrapper_script()
    |
    +-- create_schedule_scripts()
    |
    v
.env created
sync.py created
schedule_sync.ps1 / .sh created
```

---

## Security & Privacy

### What's Stored Locally
- `.env` with `SP_DC=...` (your session cookie)
- Temporary copies of browser databases (deleted after reading)

### What's Deleted
- Temporary cookie database files
- No sensitive data persists

### What's Protected
- `.env` is in `.gitignore` (won't commit to GitHub)
- Cookie is local-only (never transmitted)
- Read-only access to browser database

---

## Troubleshooting

### Script Can't Find sp_dc Automatically
**Possible causes:**
1. Not logged into Spotify
2. Using unsupported browser
3. Browser stores cookies differently

**Solution:** Use manual entry when prompted

### Permission Denied on setup.ps1
```powershell
PowerShell -ExecutionPolicy Bypass -File setup.ps1
```

### Permission Denied on setup.sh
```bash
chmod +x setup.sh
bash setup.sh
```

### .env Already Exists
Setup replaces it with new sp_dc (keeps it updated)

---

## Migration from Main Branch

If you're on the main branch:

1. Switch to solution branch
2. Run `PowerShell -ExecutionPolicy Bypass -File setup.ps1`
3. All old .env and sync scripts still work
4. Everything is backwards compatible

No data loss, no breaking changes!

---

## Future Enhancements

Possible improvements:
- [ ] GUI setup wizard
- [ ] Selenium-based browser automation
- [ ] Docker containerization
- [ ] Cloud deployment integration
- [ ] Multi-user support
- [ ] Webhook notifications for sync

---

## Summary

| Aspect | Main Branch | Solution Branch |
|--------|------------|-----------------|
| Setup Time | 15 minutes | 2 minutes |
| Manual Work | High | None |
| Browser Dependency | Manual | Automatic |
| Complexity | Medium | Simple |
| User Experience | Good | Excellent |
| Support Needed | Yes | Minimal |

---

## Next Steps

1. **Clone this branch**
2. **Run setup:** `PowerShell -ExecutionPolicy Bypass -File setup.ps1`
3. **Verify:** Check `scripts/.env` was created
4. **Sync:** `python sync.py`
5. **View:** http://localhost:3000

**Total time: ~5 minutes!** ✨

