@echo off
echo Checking JS files...
echo.
dir app\static\*.js
echo.
if exist "app\static\vue.global.prod.js" (
    echo OK: vue.global.prod.js exists
) else (
    echo MISSING: vue.global.prod.js
)
if exist "app\static\openseadragon.min.js" (
    echo OK: openseadragon.min.js exists
) else (
    echo MISSING: openseadragon.min.js
)
echo.
pause
