# Download CDN resources for WSI Viewer
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Downloading WSI Viewer Dependencies" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$jsDir = "app\static\js"

# Create directory if it doesn't exist
if (!(Test-Path $jsDir)) {
    Write-Host "Creating directory: $jsDir" -ForegroundColor Yellow
    New-Item -ItemType Directory -Force -Path $jsDir | Out-Null
}

# Download Vue.js
Write-Host "[1/2] Downloading Vue.js..." -ForegroundColor Green
try {
    Invoke-WebRequest -Uri "https://unpkg.com/vue@3/dist/vue.global.prod.js" -OutFile "$jsDir\vue.global.prod.js"
    $size = (Get-Item "$jsDir\vue.global.prod.js").Length / 1MB
    Write-Host "  ✓ Vue.js downloaded successfully ($($size.ToString('F2')) MB)" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Failed to download Vue.js: $_" -ForegroundColor Red
    Write-Host "  Please download manually from: https://unpkg.com/vue@3/dist/vue.global.prod.js" -ForegroundColor Yellow
}

Write-Host ""

# Download OpenSeadragon
Write-Host "[2/2] Downloading OpenSeadragon..." -ForegroundColor Green
try {
    Invoke-WebRequest -Uri "https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js" -OutFile "$jsDir\openseadragon.min.js"
    $size = (Get-Item "$jsDir\openseadragon.min.js").Length / 1MB
    Write-Host "  ✓ OpenSeadragon downloaded successfully ($($size.ToString('F2')) MB)" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Failed to download OpenSeadragon: $_" -ForegroundColor Red
    Write-Host "  Please download manually from: https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan

# Check if both files exist
$vueExists = Test-Path "$jsDir\vue.global.prod.js"
$osdExists = Test-Path "$jsDir\openseadragon.min.js"

if ($vueExists -and $osdExists) {
    Write-Host "✓ All files downloaded successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "1. HTML template has been updated to use local files" -ForegroundColor White
    Write-Host "2. Restart the server (Ctrl+C then run again):" -ForegroundColor White
    Write-Host "   uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload" -ForegroundColor Yellow
    Write-Host "3. Open browser and press Ctrl+F5 to hard refresh" -ForegroundColor White
} else {
    Write-Host "✗ Some files are missing" -ForegroundColor Red
    Write-Host ""
    if (!$vueExists) {
        Write-Host "  Missing: vue.global.prod.js" -ForegroundColor Red
    }
    if (!$osdExists) {
        Write-Host "  Missing: openseadragon.min.js" -ForegroundColor Red
    }
    Write-Host ""
    Write-Host "Please check your internet connection and try again" -ForegroundColor Yellow
}

Write-Host "========================================" -ForegroundColor Cyan
