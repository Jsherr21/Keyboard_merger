@echo off
REM Keyboard Merger GUI Launcher
REM This script must be run as Administrator

title Keyboard Merger GUI

echo ================================================
echo      Keyboard Merger - GUI Launcher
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
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from https://www.python.org/
    echo.
    pause
    exit /b 1
)

echo.
echo Starting Keyboard Merger GUI...
echo.

python keyboard_merger_gui.py

if %errorLevel% neq 0 (
    echo.
    echo ERROR: Failed to start Keyboard Merger GUI
    echo.
    pause
)
