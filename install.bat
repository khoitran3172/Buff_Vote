@echo off
echo ============================================
echo AUTO INSTALL DEPENDENCIES
echo ============================================
echo.

echo [1/3] Installing Python packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install Python packages
    pause
    exit /b 1
)
echo OK - Python packages installed
echo.

echo [2/3] Installing Playwright browsers...
playwright install chromium
if %errorlevel% neq 0 (
    echo ERROR: Failed to install Playwright browsers
    pause
    exit /b 1
)
echo OK - Playwright browsers installed
echo.

echo [3/3] Installing system dependencies...
playwright install-deps chromium
if %errorlevel% neq 0 (
    echo WARNING: Failed to install system dependencies
    echo This is optional, you can continue
)
echo OK - System dependencies installed
echo.

echo ============================================
echo INSTALLATION COMPLETED SUCCESSFULLY!
echo ============================================
echo You can now run: python buff.py
echo.
pause
