@echo off
REM Install dependencies for Keyboard Merger
REM This script must be run as Administrator

title Keyboard Merger - Install Dependencies

echo ================================================
echo   Keyboard Merger - Dependency Installation
echo ================================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator!
    echo.
    echo Right-click this file and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

echo Checking Python installation...
python --version
if %errorLevel% neq 0 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo.
echo Installing required Python packages...
echo.

pip install -r requirements.txt

if %errorLevel% equ 0 (
    echo.
    echo ================================================
    echo   Installation completed successfully!
    echo ================================================
    echo.
    echo You can now run the Keyboard Merger using:
    echo   - start_gui.bat (for GUI interface)
    echo   - start_cli.bat (for command line)
    echo.
) else (
    echo.
    echo ERROR: Installation failed
    echo.
    echo Try running: pip install keyboard pynput pywin32
    echo.
)

pause
