@echo off
REM ============================================================================
REM PyCharm Crash Fix - One-Click Solution
REM ============================================================================
REM This script will:
REM 1. Run the PowerShell configuration script
REM 2. Display next steps
REM ============================================================================

echo.
echo ========================================
echo   PyCharm Crash Fix - Quick Start
echo ========================================
echo.
echo This will configure PyCharm to prevent crashes.
echo.
pause

echo.
echo Step 1: Running configuration script...
echo.

powershell -ExecutionPolicy Bypass -File "%~dp0fix_pycharm_config.ps1"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo   Configuration Complete!
    echo ========================================
    echo.
    echo Next Steps (MUST be done manually in PyCharm):
    echo.
    echo 1. Exclude these directories:
    echo    - Slicer-main      (Right-click ^> Mark Directory as ^> Excluded)
    echo    - itksnap-master   (Right-click ^> Mark Directory as ^> Excluded)
    echo    - data             (Right-click ^> Mark Directory as ^> Excluded)
    echo    - .venv            (Right-click ^> Mark Directory as ^> Excluded)
    echo.
    echo 2. Increase memory:
    echo    Help ^> Edit Custom VM Options
    echo    Add: -Xmx4096m
    echo.
    echo 3. Clear cache:
    echo    File ^> Invalidate Caches / Restart
    echo.
    echo For detailed instructions, see:
    echo   - PYCHARM_QUICK_FIX.md
    echo   - PYCHARM_CRASH_FIX.md
    echo.
    pause
) else (
    echo.
    echo ========================================
    echo   Error Occurred
    echo ========================================
    echo.
    echo Please check the error message above.
    echo Make sure you have PowerShell installed.
    echo.
    pause
    exit /b 1
)
