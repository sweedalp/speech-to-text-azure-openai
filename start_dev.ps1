# PowerShell script to start both frontend and backend in development mode

Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "  Speech-to-Text Application - Dev Startup   " -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
if (!(Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Python not found. Please install Python 3.8+" -ForegroundColor Red
    exit 1
}

# Check if Node.js is installed
if (!(Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Node.js not found. Please install Node.js 16+" -ForegroundColor Red
    exit 1
}

Write-Host "✅ Python found: " -NoNewline -ForegroundColor Green
python --version

Write-Host "✅ Node.js found: " -NoNewline -ForegroundColor Green
node --version
Write-Host ""

# Check if virtual environment exists
if (!(Test-Path ".\venv")) {
    Write-Host "⚠️  Virtual environment not found. Creating..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "✅ Virtual environment created" -ForegroundColor Green
}

# Check if frontend node_modules exists
if (!(Test-Path ".\frontend\node_modules")) {
    Write-Host "⚠️  Frontend dependencies not installed" -ForegroundColor Yellow
    Write-Host "📦 Installing frontend dependencies (this may take a few minutes)..." -ForegroundColor Yellow
    Set-Location frontend
    npm install
    Set-Location ..
    Write-Host "✅ Frontend dependencies installed" -ForegroundColor Green
}

Write-Host ""
Write-Host "🚀 Starting application..." -ForegroundColor Cyan
Write-Host ""

# Function to start backend
$backendScript = {
    Set-Location $using:PWD
    .\venv\Scripts\Activate.ps1
    Write-Host "🔧 Starting Flask Backend (Port 5000)..." -ForegroundColor Blue
    python app.py
}

# Function to start frontend
$frontendScript = {
    Set-Location $using:PWD
    Set-Location frontend
    Write-Host "⚛️  Starting React Frontend (Port 3000)..." -ForegroundColor Green
    npm run dev
}

Write-Host "Starting servers in background..." -ForegroundColor Cyan
Write-Host ""
Write-Host "📋 Instructions:" -ForegroundColor Yellow
Write-Host "  • Backend API: http://localhost:5000" -ForegroundColor White
Write-Host "  • Frontend App: http://localhost:3000" -ForegroundColor White
Write-Host "  • Press Ctrl+C to stop the servers" -ForegroundColor White
Write-Host ""
Write-Host "⏳ Waiting for servers to start..." -ForegroundColor Yellow
Write-Host ""

# Start both servers
Start-Job -ScriptBlock $backendScript -Name "Backend" | Out-Null
Start-Sleep -Seconds 2
Start-Job -ScriptBlock $frontendScript -Name "Frontend" | Out-Null

# Wait a bit for servers to start
Start-Sleep -Seconds 3

Write-Host "✅ Servers are starting!" -ForegroundColor Green
Write-Host ""
Write-Host "📊 Job Status:" -ForegroundColor Cyan
Get-Job | Format-Table -AutoSize

Write-Host ""
Write-Host "🌐 Opening browser in 5 seconds..." -ForegroundColor Cyan
Start-Sleep -Seconds 5

# Open browser
Start-Process "http://localhost:3000"

Write-Host ""
Write-Host "✨ Application is running!" -ForegroundColor Green
Write-Host ""
Write-Host "To view logs:" -ForegroundColor Yellow
Write-Host "  • Backend: Get-Job -Name Backend | Receive-Job" -ForegroundColor White
Write-Host "  • Frontend: Get-Job -Name Frontend | Receive-Job" -ForegroundColor White
Write-Host ""
Write-Host "To stop:" -ForegroundColor Yellow
Write-Host "  • Press Ctrl+C, then run: Get-Job | Stop-Job; Get-Job | Remove-Job" -ForegroundColor White
Write-Host ""

# Keep script running and show logs
try {
    Write-Host "📡 Monitoring servers (Press Ctrl+C to stop)..." -ForegroundColor Cyan
    Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
    Write-Host ""
    
    while ($true) {
        Start-Sleep -Seconds 5
        
        # Check if jobs are still running
        $jobs = Get-Job
        if ($jobs.Count -lt 2) {
            Write-Host "⚠️  One or more servers stopped!" -ForegroundColor Red
            Get-Job | Format-Table -AutoSize
            break
        }
    }
} finally {
    Write-Host ""
    Write-Host "🛑 Stopping servers..." -ForegroundColor Yellow
    Get-Job | Stop-Job
    Get-Job | Remove-Job
    Write-Host "✅ Servers stopped" -ForegroundColor Green
}
