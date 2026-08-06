#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Automated Setup for Spotify Artists Dashboard
Extracts sp_dc from browser cookies and sets up environment automatically
"""

import os
import sys
import sqlite3
import json
import base64
import shutil
from pathlib import Path
from typing import Optional, Dict, Any
import platform

# Fix Unicode output on Windows
if platform.system() == "Windows":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")


def find_spotify_cookie_in_browsers() -> Optional[str]:
    """
    Attempt to extract sp_dc cookie from various browsers automatically.
    Tries Chrome, Firefox, Edge in order.
    """
    
    if platform.system() == "Windows":
        return find_spotify_cookie_windows()
    elif platform.system() == "Darwin":
        return find_spotify_cookie_mac()
    elif platform.system() == "Linux":
        return find_spotify_cookie_linux()
    
    return None


def find_spotify_cookie_windows() -> Optional[str]:
    """Extract sp_dc from Windows browsers"""
    
    # Try Chrome
    chrome_cookie_path = Path.home() / "AppData/Local/Google/Chrome/User Data/Default/Cookies"
    if chrome_cookie_path.exists():
        sp_dc = extract_cookie_from_chrome_db(chrome_cookie_path)
        if sp_dc:
            print("[OK] Found sp_dc in Chrome cookies")
            return sp_dc
    
    # Try Edge
    edge_cookie_path = Path.home() / "AppData/Local/Microsoft/Edge/User Data/Default/Cookies"
    if edge_cookie_path.exists():
        sp_dc = extract_cookie_from_chrome_db(edge_cookie_path)
        if sp_dc:
            print("[OK] Found sp_dc in Edge cookies")
            return sp_dc
    
    # Try Firefox
    sp_dc = extract_cookie_from_firefox_windows()
    if sp_dc:
        print("[OK] Found sp_dc in Firefox cookies")
        return sp_dc
    
    return None


def find_spotify_cookie_mac() -> Optional[str]:
    """Extract sp_dc from macOS browsers"""
    
    # Try Chrome
    chrome_cookie_path = Path.home() / "Library/Application Support/Google/Chrome/Default/Cookies"
    if chrome_cookie_path.exists():
        sp_dc = extract_cookie_from_chrome_db(chrome_cookie_path)
        if sp_dc:
            print("[OK] Found sp_dc in Chrome cookies")
            return sp_dc
    
    # Try Firefox
    sp_dc = extract_cookie_from_firefox_mac()
    if sp_dc:
        print("[OK] Found sp_dc in Firefox cookies")
        return sp_dc
    
    return None


def find_spotify_cookie_linux() -> Optional[str]:
    """Extract sp_dc from Linux browsers"""
    
    # Try Chrome
    chrome_cookie_path = Path.home() / ".config/google-chrome/Default/Cookies"
    if chrome_cookie_path.exists():
        sp_dc = extract_cookie_from_chrome_db(chrome_cookie_path)
        if sp_dc:
            print("[OK] Found sp_dc in Chrome cookies")
            return sp_dc
    
    # Try Firefox
    sp_dc = extract_cookie_from_firefox_linux()
    if sp_dc:
        print("[OK] Found sp_dc in Firefox cookies")
        return sp_dc
    
    return None


def extract_cookie_from_chrome_db(db_path: Path) -> Optional[str]:
    """Extract sp_dc from Chrome SQLite database"""
    
    try:
        # Make a temporary copy (Chrome locks the db)
        if platform.system() == "Windows":
            temp_db = Path.home() / "AppData/Local/Temp/spotify_cookies.db"
        else:
            temp_db = Path("/tmp/spotify_cookies.db")
        
        shutil.copy2(db_path, temp_db)
        
        conn = sqlite3.connect(temp_db)
        cursor = conn.cursor()
        
        cursor.execute("SELECT value FROM cookies WHERE name='sp_dc' AND host_key LIKE '%spotify%'")
        result = cursor.fetchone()
        
        conn.close()
        temp_db.unlink()  # Delete temp file
        
        if result:
            return result[0]
    except Exception as e:
        pass  # Silent fail, try next browser
    
    return None


def extract_cookie_from_firefox_windows() -> Optional[str]:
    """Extract sp_dc from Firefox on Windows"""
    
    try:
        firefox_profile_path = Path.home() / "AppData/Roaming/Mozilla/Firefox/Profiles"
        if not firefox_profile_path.exists():
            return None
        
        # Find the default profile
        profiles = list(firefox_profile_path.glob("*.default-release"))
        if not profiles:
            profiles = list(firefox_profile_path.glob("*.default"))
        
        if not profiles:
            return None
        
        cookies_db = profiles[0] / "cookies.sqlite"
        if not cookies_db.exists():
            return None
        
        return extract_cookie_from_firefox_db(cookies_db)
    except Exception:
        pass
    
    return None


def extract_cookie_from_firefox_mac() -> Optional[str]:
    """Extract sp_dc from Firefox on macOS"""
    
    try:
        firefox_profile_path = Path.home() / "Library/Application Support/Firefox/Profiles"
        if not firefox_profile_path.exists():
            return None
        
        profiles = list(firefox_profile_path.glob("*.default-release"))
        if not profiles:
            profiles = list(firefox_profile_path.glob("*.default"))
        
        if not profiles:
            return None
        
        cookies_db = profiles[0] / "cookies.sqlite"
        if not cookies_db.exists():
            return None
        
        return extract_cookie_from_firefox_db(cookies_db)
    except Exception:
        pass
    
    return None


def extract_cookie_from_firefox_linux() -> Optional[str]:
    """Extract sp_dc from Firefox on Linux"""
    
    try:
        firefox_profile_path = Path.home() / ".mozilla/firefox"
        if not firefox_profile_path.exists():
            return None
        
        profiles = list(firefox_profile_path.glob("*.default-release"))
        if not profiles:
            profiles = list(firefox_profile_path.glob("*.default"))
        
        if not profiles:
            return None
        
        cookies_db = profiles[0] / "cookies.sqlite"
        if not cookies_db.exists():
            return None
        
        return extract_cookie_from_firefox_db(cookies_db)
    except Exception:
        pass
    
    return None


def extract_cookie_from_firefox_db(db_path: Path) -> Optional[str]:
    """Extract sp_dc from Firefox SQLite database"""
    
    try:
        if platform.system() == "Windows":
            temp_db = Path.home() / "AppData/Local/Temp/firefox_cookies.db"
        else:
            temp_db = Path("/tmp/firefox_cookies.db")
        
        shutil.copy2(db_path, temp_db)
        
        conn = sqlite3.connect(temp_db)
        cursor = conn.cursor()
        
        cursor.execute("SELECT value FROM moz_cookies WHERE name='sp_dc' AND host LIKE '%spotify%'")
        result = cursor.fetchone()
        
        conn.close()
        temp_db.unlink()
        
        if result:
            return result[0]
    except Exception:
        pass
    
    return None


def create_env_file(sp_dc: str, scripts_dir: Path) -> bool:
    """Create or update .env file with sp_dc"""
    
    env_file = scripts_dir / ".env"
    
    try:
        with open(env_file, "w") as f:
            f.write(f"SP_DC={sp_dc}\n")
        
        print(f"[OK] Created .env file: {env_file}")
        return True
    except Exception as e:
        print(f"[ERROR] Failed to create .env: {e}")
        return False


def create_wrapper_script(project_root: Path) -> bool:
    """Create a wrapper script for easy syncing"""
    
    sync_script = project_root / "sync.py"
    
    content = '''#!/usr/bin/env python3
"""
Spotify Artists Sync - Automated Wrapper
Run this to sync latest Spotify data
"""

import os
import sys
import asyncio
from pathlib import Path

# Add scripts directory to path
scripts_dir = Path(__file__).parent / "scripts"
sys.path.insert(0, str(scripts_dir))

# Import the main sync script
from fetch_artists import main as fetch_main

if __name__ == "__main__":
    print("=" * 70)
    print("SPOTIFY ARTISTS SYNC - Starting")
    print("=" * 70)
    
    try:
        asyncio.run(fetch_main())
        print("=" * 70)
        print("[OK] SYNC COMPLETE - Data updated successfully!")
        print("=" * 70)
        sys.exit(0)
    except Exception as e:
        print("=" * 70)
        print(f"[ERROR] SYNC FAILED - {e}")
        print("=" * 70)
        sys.exit(1)
'''
    
    try:
        with open(sync_script, "w") as f:
            f.write(content)
        
        # Make executable on Unix
        if os.name != "nt":
            os.chmod(sync_script, 0o755)
        
        print(f"[OK] Created sync wrapper: {sync_script}")
        return True
    except Exception as e:
        print(f"[ERROR] Failed to create sync wrapper: {e}")
        return False


def create_schedule_scripts(project_root: Path) -> bool:
    """Create scheduling scripts for different OS"""
    
    # Windows Task Scheduler script
    if platform.system() == "Windows":
        ps_script = project_root / "schedule_sync.ps1"
        content = f'''# Spotify Artists Sync - Windows Task Scheduler Setup
$action = New-ScheduledTaskAction -Execute "python.exe" -Argument "{project_root}\\sync.py"
$trigger = New-ScheduledTaskTrigger -Daily -At 6:00AM
$settings = New-ScheduledTaskSettingsSet -RunOnlyIfNetworkAvailable
Register-ScheduledTask -TaskName "Spotify Artists Sync" -Action $action -Trigger $trigger -Settings $settings -RunLevel Highest
Write-Host "[OK] Scheduled daily sync at 6:00 AM"
'''
        try:
            with open(ps_script, "w") as f:
                f.write(content)
            print(f"[OK] Created Windows scheduler script: {ps_script}")
        except Exception as e:
            print(f"[WARNING] Could not create scheduler script: {e}")
    
    # Cron job for Unix
    elif platform.system() in ["Linux", "Darwin"]:
        cron_script = project_root / "schedule_sync.sh"
        content = f'''#!/bin/bash
# Add to crontab: 0 6 * * * {project_root}/schedule_sync.sh
cd {project_root}
python3 sync.py >> sync.log 2>&1
echo "$(date): Sync completed" >> sync.log
'''
        try:
            with open(cron_script, "w") as f:
                f.write(content)
            os.chmod(cron_script, 0o755)
            print(f"[OK] Created Unix scheduler script: {cron_script}")
        except Exception as e:
            print(f"[WARNING] Could not create scheduler script: {e}")
    
    return True


def main():
    """Main setup automation"""
    
    print("=" * 70)
    print("SPOTIFY ARTISTS DASHBOARD - AUTOMATED SETUP")
    print("=" * 70)
    print()
    
    # Get project root
    project_root = Path(__file__).parent.parent
    scripts_dir = project_root / "scripts"
    
    print("Project root:", project_root)
    print()
    
    # Step 1: Try to extract sp_dc
    print("Searching for Spotify session cookie (sp_dc)...")
    print()
    
    sp_dc = find_spotify_cookie_in_browsers()
    
    if not sp_dc:
        print()
        print("[ERROR] Could not automatically find sp_dc cookie")
        print()
        print("This usually happens if:")
        print("  1. You haven't logged into Spotify in your browser")
        print("  2. Your browser stores cookies differently")
        print("  3. You're using an unsupported browser")
        print()
        print("MANUAL OPTION:")
        print("  1. Open: https://open.spotify.com")
        print("  2. Log in if needed")
        print("  3. Press: F12 (DevTools)")
        print("  4. Go to: Application > Cookies")
        print("  5. Find: 'sp_dc' cookie")
        print("  6. Copy: The entire value")
        print()
        
        sp_dc = input("Paste your sp_dc value here: ").strip()
        
        if not sp_dc:
            print("[ERROR] No sp_dc provided. Setup cancelled.")
            return False
    
    print()
    print("[OK] Got sp_dc cookie!")
    print(f"  Value: {sp_dc[:50]}...{sp_dc[-10:]}")
    print()
    
    # Step 2: Create .env file
    print("Creating .env file...")
    if not create_env_file(sp_dc, scripts_dir):
        print("[ERROR] Failed to create .env file")
        return False
    
    # Step 3: Create wrapper script
    print()
    print("Creating sync wrapper script...")
    if not create_wrapper_script(project_root):
        print("[WARNING] Failed to create wrapper (non-critical)")
    
    # Step 4: Create scheduling scripts
    print()
    print("Creating scheduling scripts...")
    create_schedule_scripts(project_root)
    
    # Final summary
    print()
    print("=" * 70)
    print("[OK] SETUP COMPLETE!")
    print("=" * 70)
    print()
    print("NEXT STEPS:")
    print()
    print("1. Run first sync (fetches all artist data):")
    print(f"   python {project_root / 'sync.py'}")
    print()
    print("2. View dashboard:")
    print("   http://localhost:3000")
    print()
    print("3. Schedule automatic daily syncs (optional):")
    if platform.system() == "Windows":
        print(f"   PowerShell -ExecutionPolicy Bypass -File {project_root / 'schedule_sync.ps1'}")
    else:
        print(f"   crontab -e")
        print(f"   # Add: 0 6 * * * {project_root / 'schedule_sync.sh'}")
    print()
    print("=" * 70)
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
