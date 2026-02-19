# Simple start script - Manual approach
# Run this if start_dev.ps1 doesn't work

Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "  Speech-to-Text - Simple Start              " -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "📋 Instructions:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Open a NEW PowerShell window" -ForegroundColor White
Write-Host "2. Run these commands:" -ForegroundColor White
Write-Host ""
Write-Host "   cd c:\Users\HP\Downloads\python_projects\Speech_To_Text" -ForegroundColor Green
Write-Host "   .\venv\Scripts\Activate.ps1" -ForegroundColor Green
Write-Host "   python app.py" -ForegroundColor Green
Write-Host ""
Write-Host "3. Keep that window open" -ForegroundColor White
Write-Host ""
Write-Host "4. In THIS window, press Enter to continue..." -ForegroundColor Yellow
Read-Host

Write-Host ""
Write-Host "Starting React frontend..." -ForegroundColor Cyan
Set-Location frontend
npm run dev
