#!/bin/bash

# Spotify Artists Dashboard - Automated Setup (Unix/Linux/macOS)

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPTS_DIR="$PROJECT_ROOT/scripts"

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║     SPOTIFY ARTISTS DASHBOARD - AUTOMATED SETUP               ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

echo "📍 Project root: $PROJECT_ROOT"
echo ""

# Check if Python is installed
echo "🔍 Checking for Python..."
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

PYTHON_VERSION=$(python3 --version)
echo "✓ Python found: $PYTHON_VERSION"
echo ""

# Run the setup automation script
echo "🚀 Starting automated setup..."
echo ""

python3 "$SCRIPTS_DIR/setup_automation.py"

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Setup completed successfully!"
    echo ""
    
    # Ask if they want to run sync now
    read -p "Run first sync now? (y/n) " -n 1 -r
    echo ""
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo ""
        echo "🔄 Starting sync..."
        echo ""
        
        python3 "$PROJECT_ROOT/sync.py"
        
        if [ $? -eq 0 ]; then
            echo ""
            echo "✓ Sync completed!"
            echo ""
            echo "Dashboard available at: http://localhost:3000"
        fi
    fi
else
    echo ""
    echo "✗ Setup failed!"
    exit 1
fi
