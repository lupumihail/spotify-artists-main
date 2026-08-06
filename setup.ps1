# Spotify Artists Dashboard - Automated Setup
# Run this script to automatically set up the dashboard

Write-Host "╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║     SPOTIFY ARTISTS DASHBOARD - AUTOMATED SETUP               ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Get the script's directory (project root)
$projectRoot = Split-Path -Parent $PSCommandPath
$scriptsDir = Join-Path $projectRoot "scripts"

Write-Host "📍 Project root: $projectRoot" -ForegroundColor Green
Write-Host ""

# Check if Python is installed
Write-Host "🔍 Checking for Python..." -ForegroundColor Cyan
$pythonCheck = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ Python not found. Please install Python 3.8+" -ForegroundColor Red
    exit 1
}
Write-Host "✓ Python found: $pythonCheck" -ForegroundColor Green
Write-Host ""

# Run the setup automation script
Write-Host "🚀 Starting automated setup..." -ForegroundColor Cyan
Write-Host ""

python "$scriptsDir/setup_automation.py"

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "✓ Setup completed successfully!" -ForegroundColor Green
    
    # Ask if they want to run sync now
    Write-Host ""
    $runNow = Read-Host "Run first sync now? (y/n)"
    
    if ($runNow -eq "y" -or $runNow -eq "Y") {
        Write-Host ""
        Write-Host "🔄 Starting sync..." -ForegroundColor Cyan
        Write-Host ""
        
        python "$projectRoot/sync.py"
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "✓ Sync completed!" -ForegroundColor Green
            Write-Host ""
            Write-Host "Dashboard available at: http://localhost:3000" -ForegroundColor Yellow
        }
    }
} else {
    Write-Host ""
    Write-Host "✗ Setup failed!" -ForegroundColor Red
    exit 1
}
