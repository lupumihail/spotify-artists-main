# Spotify Artists Dashboard - Automated Solution

## Overview

This is the **fully automated solution** where users don't have to manually extract sp_dc or create `.env` files. Everything is automated.

### What Changed

**Before (Manual):**
1. Open browser DevTools
2. Find sp_dc cookie
3. Copy it
4. Create .env file
5. Paste sp_dc
6. Run script

**Now (Automated):**
1. Run one setup script
2. Done!

---

## Quick Start (One Command)

### Windows
```powershell
PowerShell -ExecutionPolicy Bypass -File setup.ps1
```

### macOS / Linux
```bash
bash setup.sh
```

---

## What The Automation Does

### 1. **Automatic Cookie Extraction**
- Searches Chrome, Firefox, Edge browsers automatically
- Reads browser cookie database
- Extracts `sp_dc` cookie for you
- No manual browser inspection needed

### 2. **Environment Setup**
- Creates `.env` file automatically
- Stores `sp_dc` securely
- Sets up all required variables

### 3. **Wrapper Scripts**
- Creates `sync.py` for easy syncing
- Simple: `python sync.py`
- Shows status and messages

### 4. **Scheduling Setup**
- Creates scripts for automatic daily syncs
- Windows: PowerShell script for Task Scheduler
- Unix/Linux/macOS: Bash script for crontab

---

## File Structure

```
spotify-artists-main/
├── setup.ps1                      ← Windows: Run this
├── setup.sh                       ← Unix/Linux/macOS: Run this
├── sync.py                        ← Wrapper to run sync
├── schedule_sync.ps1              ← (Created) Windows scheduler
├── schedule_sync.sh               ← (Created) Unix scheduler
├── scripts/
│   ├── setup_automation.py        ← Automation logic
│   ├── fetch_artists.py           ← Original sync script
│   ├── .env                       ← (Created) Has SP_DC
│   └── ...
└── ...
```

---

## How It Works

### Step 1: Run Setup
```bash
PowerShell -ExecutionPolicy Bypass -File setup.ps1
```

### Step 2: Automation Script
```
setup_automation.py
  ↓ (Attempts automatic extraction)
  ├─ Checks Chrome
  ├─ Checks Firefox  
  ├─ Checks Edge
  └─ Checks Safari (partial support)
```

### Step 3: If Found Automatically
```
✓ sp_dc found in Chrome
  ↓
Creates .env file
  ↓
Creates sync.py wrapper
  ↓
Creates scheduler scripts
  ↓
Ready to sync!
```

### Step 4: If Not Found Automatically
```
✗ Could not find sp_dc
  ↓
Prompts user to paste manually
  (User: Open Spotify → DevTools → Copy sp_dc)
  ↓
Creates .env with provided value
  ↓
Ready to sync!
```

### Step 5: Optional - Run First Sync
```
Setup script prompts: "Run first sync now?"
  ↓ YES
python sync.py
  ↓
Fetches all artist data
  ↓
Saves to JSON
  ↓
Dashboard ready at localhost:3000
```

---

## Browser Support

| Browser | Support | Method |
|---------|---------|--------|
| Chrome | ✅ Full | SQLite database extraction |
| Firefox | ✅ Full | SQLite database extraction |
| Edge | ✅ Full | SQLite database extraction |
| Safari | ⚠️ Partial | Binary format (attempted) |
| Opera | ❌ No | Not implemented |

---

## Usage Examples

### First Time Setup
```powershell
PS C:\spotify-artists-main> PowerShell -ExecutionPolicy Bypass -File setup.ps1

╔════════════════════════════════════════════════════════════════╗
║     SPOTIFY ARTISTS DASHBOARD - AUTOMATED SETUP               ║
╚════════════════════════════════════════════════════════════════╝

📍 Project root: C:\Users\user\Desktop\spotify-artists-main

🔍 Checking for Python...
✓ Python found: Python 3.9.13

🚀 Starting automated setup...

🔍 Searching for Spotify session cookie (sp_dc)...
✓ Found sp_dc in Chrome cookies
✓ Got sp_dc cookie!
  Value: AQCx5nZ9L8xQ...XXXX

📝 Creating .env file...
✓ Created .env file: C:\...\scripts\.env

🔧 Creating sync wrapper script...
✓ Created sync wrapper: C:\...\sync.py

📅 Creating scheduling scripts...
✓ Created Windows scheduler script: C:\...\schedule_sync.ps1

════════════════════════════════════════════════════════════════
✓ SETUP COMPLETE!
════════════════════════════════════════════════════════════════

NEXT STEPS:

1. Run first sync (fetches all artist data):
   python C:\Users\user\Desktop\spotify-artists-main\sync.py

2. View dashboard:
   http://localhost:3000

3. Schedule automatic daily syncs (optional):
   PowerShell -ExecutionPolicy Bypass -File C:\...\schedule_sync.ps1

════════════════════════════════════════════════════════════════

Run first sync now? (y/n): y

🔄 Starting sync...

═══════════════════════════════════════════════════════════════
SPOTIFY ARTISTS SYNC
═══════════════════════════════════════════════════════════════

✓ SYNC COMPLETE - Dashboard updated!

View at: http://localhost:3000
═══════════════════════════════════════════════════════════════
```

### Regular Syncing
```powershell
PS C:\spotify-artists-main> python sync.py

═══════════════════════════════════════════════════════════════
SPOTIFY ARTISTS SYNC
═══════════════════════════════════════════════════════════════

2026-08-06 12:30:45 - INFO - Loaded 178420 city entries
2026-08-06 12:30:46 - INFO - Fetched 850 artist IDs
2026-08-06 12:30:46 - INFO - Resolved 1013 total artists
[+] Got new token (version 1)
    - Expires in: 3600 min 0 sec
✓ Fetching artist overview for Bruno Mars...

(... 10 minutes later ...)

✓ SYNC COMPLETE - Dashboard updated!

View at: http://localhost:3000
```

### Schedule Daily Syncs
```powershell
# Windows: Create scheduled task
PS C:\spotify-artists-main> PowerShell -ExecutionPolicy Bypass -File schedule_sync.ps1
✓ Scheduled daily sync at 6:00 AM
```

---

## Features

### ✅ Implemented
- [x] Automatic Chrome cookie extraction
- [x] Automatic Firefox cookie extraction
- [x] Automatic Edge cookie extraction
- [x] Fallback to manual entry
- [x] .env file creation
- [x] sync.py wrapper
- [x] Windows scheduler setup
- [x] Unix scheduler setup
- [x] Error handling
- [x] Cross-platform support

### 🔄 Future Enhancements
- [ ] Selenium for browser automation if automation isn't possible
- [ ] Config wizard for advanced users
- [ ] GUI setup tool
- [ ] Docker support
- [ ] Cloud deployment

---

## Troubleshooting

### Browser Cookie Not Found
**Problem:** Setup says "Could not automatically find sp_dc"

**Solutions:**
1. Make sure you're logged into Spotify in the browser
2. Try another browser (Chrome → Firefox)
3. Manually paste sp_dc when prompted
4. Clear browser cookies and log in again

### Permission Denied on setup.ps1
**Problem:** PowerShell says execution policy denied

**Solution:** Use the provided bypass:
```powershell
PowerShell -ExecutionPolicy Bypass -File setup.ps1
```

### "Paste your sp_dc value" Prompt
**Problem:** Setup couldn't find cookie automatically

**Solution:** Manually provide it:
1. Open Spotify.com
2. Press F12 → Application → Cookies
3. Find "sp_dc"
4. Copy value
5. Paste in terminal

### Permission Denied on setup.sh
**Problem:** Bash says permission denied

**Solution:**
```bash
chmod +x setup.sh
bash setup.sh
```

### .env Already Exists
**Problem:** Setup wants to overwrite .env

**Solution:** Setup will replace old .env with new sp_dc (keeps your cookie up to date)

---

## Security

### What's Stored
- **sp_dc cookie** in `.env` (local only)
- Temporary copies of browser databases (deleted after reading)
- No passwords or sensitive data

### What's NOT Stored
- Your Spotify password
- Your email/username
- Your account information
- Payment data

### Protection
- .env is in .gitignore (won't commit to GitHub)
- Cookie is local-only (not transmitted anywhere)
- Read-only from browser database
- Temporary files are deleted

---

## For Developers

### How the Automation Works

#### 1. Browser Detection
```python
def find_spotify_cookie_in_browsers() -> Optional[str]:
    if platform.system() == "Windows":
        return find_spotify_cookie_windows()
    elif platform.system() == "Darwin":
        return find_spotify_cookie_mac()
    elif platform.system() == "Linux":
        return find_spotify_cookie_linux()
```

#### 2. Cookie Extraction
```python
def extract_cookie_from_chrome_db(db_path: Path) -> Optional[str]:
    # Copy database (Chrome locks it)
    shutil.copy2(db_path, temp_db)
    
    # Query SQLite
    conn = sqlite3.connect(temp_db)
    cursor.execute("SELECT value FROM cookies WHERE name='sp_dc'")
    result = cursor.fetchone()
    
    # Clean up and return
    conn.close()
    temp_db.unlink()
    return result[0] if result else None
```

#### 3. Environment Setup
```python
def create_env_file(sp_dc: str, scripts_dir: Path) -> bool:
    env_file = scripts_dir / ".env"
    with open(env_file, "w") as f:
        f.write(f"SP_DC={sp_dc}\n")
    return True
```

### Adding Support for New Browsers

1. Add path detection for the browser
2. Implement cookie extraction for that browser
3. Add to `find_spotify_cookie_*()` function
4. Test on target OS

---

## Comparison: Manual vs Automated

| Task | Manual | Automated |
|------|--------|-----------|
| Open Spotify | ✓ 5min | ✗ Automatic |
| DevTools | ✓ 3min | ✗ Automatic |
| Find cookie | ✓ 2min | ✗ Automatic |
| Copy value | ✓ 1min | ✗ Automatic |
| Create .env | ✓ 3min | ✗ Automatic |
| Run sync | ✓ 1min | ✓ 1min |
| **TOTAL** | **~15min** | **~1min** |

---

## Migration Path

### From Manual Setup to Automated

If you already have manual setup:

1. Run `setup.ps1` (or `setup.sh`)
2. If sp_dc is found automatically → Congratulations!
3. If manual entry needed → Paste your existing sp_dc
4. Old .env is replaced with new one (same sp_dc value)
5. All systems work exactly the same

**No breaking changes!** Everything stays compatible.

---

## Command Reference

### Setup Commands

```bash
# Windows - First time setup
PowerShell -ExecutionPolicy Bypass -File setup.ps1

# Unix/Linux/macOS - First time setup
bash setup.sh

# Check if .env is configured
cat scripts/.env

# Verify sp_dc is valid
python scripts/test_auth.py
```

### Sync Commands

```bash
# Run sync from project root
python sync.py

# Or run from scripts directory
cd scripts
python fetch_artists.py

# View sync logs
cat scripts/sync.log
```

### Scheduling Commands

```bash
# Windows - Schedule automatic daily sync
PowerShell -ExecutionPolicy Bypass -File schedule_sync.ps1

# Unix - Add to crontab
crontab -e
# Add: 0 6 * * * /path/to/schedule_sync.sh
```

---

## Next Steps

1. **Run setup:** `PowerShell -ExecutionPolicy Bypass -File setup.ps1`
2. **Wait for automation to complete** (~30 seconds)
3. **Choose: Run sync now?** (yes to fetch all data)
4. **View dashboard** at http://localhost:3000
5. **Optional: Schedule daily syncs** for automatic updates

**That's it! No manual cookie extraction needed.** ✨

