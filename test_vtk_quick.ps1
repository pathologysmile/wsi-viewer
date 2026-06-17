# VTK.js NIfTI 查看器 - 一键测试脚本
# 运行此脚本将自动启动服务器并打开浏览器

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  VTK.js NIfTI Viewer - Quick Start" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if server is already running
Write-Host "[1/4] Checking server status..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8010" -TimeoutSec 2 -UseBasicParsing -ErrorAction Stop
    Write-Host "✓ Server is already running" -ForegroundColor Green
} catch {
    Write-Host "⚠ Server not running, starting now..." -ForegroundColor Yellow
    
    # Start server in background
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot'; uv run uvicorn app.main:app --host 0.0.0.0 --port 8010"
    
    Write-Host "Waiting for server to start (10 seconds)..." -ForegroundColor Gray
    Start-Sleep -Seconds 10
    
    Write-Host "✓ Server started" -ForegroundColor Green
}

Write-Host ""
Write-Host "[2/4] Running API tests..." -ForegroundColor Yellow
uv run python test_vtk_viewer.py

Write-Host ""
Write-Host "[3/4] Opening browser..." -ForegroundColor Yellow
Start-Process "http://localhost:8010"

Write-Host ""
Write-Host "[4/4] Ready!" -ForegroundColor Green
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Instructions:" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Navigate to the 'data' folder in the file tree" -ForegroundColor White
Write-Host "2. Click on 'Brats18_2013_2_1_t1.nii'" -ForegroundColor White
Write-Host "3. The VTK.js viewer will open in a new tab" -ForegroundColor White
Write-Host "4. Wait 3-5 seconds for initial loading" -ForegroundColor White
Write-Host ""
Write-Host "Features to try:" -ForegroundColor Cyan
Write-Host "  • Switch between Axial/Coronal/Sagittal views" -ForegroundColor Gray
Write-Host "  • Adjust slice position with the slider" -ForegroundColor Gray
Write-Host "  • Change window level and width" -ForegroundColor Gray
Write-Host "  • Use mouse wheel to zoom" -ForegroundColor Gray
Write-Host "  • Left-click drag to pan" -ForegroundColor Gray
Write-Host ""
Write-Host "Need help? Check: VTK_VIEWER_TEST_GUIDE.md" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
