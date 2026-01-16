@echo off
echo ========================================
echo Auto Clicker Pro - Build Script
echo ========================================
echo.

REM Check if PyInstaller is installed
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install pyinstaller
)

echo.
echo Building executable...
echo.

REM Clean previous builds
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM Build the executable
pyinstaller --clean auto_clicker.spec

echo.
if exist dist\AutoClickerPro.exe (
    echo ========================================
    echo Build completed successfully!
    echo ========================================
    echo.
    echo Executable location: dist\AutoClickerPro.exe
    echo.
    dir dist\AutoClickerPro.exe
) else (
    echo ========================================
    echo Build failed!
    echo ========================================
)

echo.
pause
