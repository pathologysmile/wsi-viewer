# WSI Browser 快速启动脚本
# 使用方法: .\start.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  WSI Browser - 快速启动" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查是否在正确的目录
if (-not (Test-Path "app\main.py")) {
    Write-Host "❌ 错误: 请在项目根目录运行此脚本" -ForegroundColor Red
    exit 1
}

# 检查虚拟环境
if (-not (Test-Path ".venv")) {
    Write-Host "⚠️  未检测到虚拟环境，正在创建..." -ForegroundColor Yellow
    python -m venv .venv
    Write-Host "✅ 虚拟环境创建成功" -ForegroundColor Green
}

# 激活虚拟环境
Write-Host "🔄 激活虚拟环境..." -ForegroundColor Yellow
. .\.venv\Scripts\Activate.ps1

# 安装依赖（如果需要）
if (-not (Test-Path ".venv\Lib\site-packages\fastapi")) {
    Write-Host "📦 安装依赖包..." -ForegroundColor Yellow
    uv sync
    Write-Host "✅ 依赖安装完成" -ForegroundColor Green
} else {
    Write-Host "✅ 依赖已安装" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  启动服务器" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "🌐 访问地址: http://localhost:8010" -ForegroundColor Green
Write-Host "📂 数据目录: D:\wsi-viewer\data" -ForegroundColor Green
Write-Host ""
Write-Host "按 Ctrl+C 停止服务器" -ForegroundColor Yellow
Write-Host ""

# 启动服务器
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
