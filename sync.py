#!/usr/bin/env python3
"""
Spotify Artists Dashboard - Sync Wrapper
Simple script to run the sync from project root
"""

import os
import sys
import asyncio
from pathlib import Path

# Add scripts directory to path
project_root = Path(__file__).parent
scripts_dir = project_root / "scripts"
sys.path.insert(0, str(scripts_dir))

# Import the main sync function
from fetch_artists import main as fetch_main


def print_header():
    print("=" * 70)
    print("SPOTIFY ARTISTS SYNC")
    print("=" * 70)
    print()


def print_footer(success=True):
    print()
    print("=" * 70)
    if success:
        print("✓ SYNC COMPLETE - Dashboard updated!")
        print()
        print("View at: http://localhost:3000")
    else:
        print("✗ SYNC FAILED")
    print("=" * 70)


if __name__ == "__main__":
    print_header()
    
    try:
        # Check if .env exists
        env_file = scripts_dir / ".env"
        if not env_file.exists():
            print("✗ .env file not found!")
            print()
            print("Run setup first:")
            print("  PowerShell -ExecutionPolicy Bypass -File setup.ps1")
            print()
            sys.exit(1)
        
        # Run the sync
        asyncio.run(fetch_main())
        print_footer(success=True)
        sys.exit(0)
        
    except KeyboardInterrupt:
        print()
        print("⚠ Sync cancelled by user")
        print_footer(success=False)
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error: {e}")
        print_footer(success=False)
        sys.exit(1)
