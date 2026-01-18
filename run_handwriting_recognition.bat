@echo off
chcp 65001 >nul
title Handwriting Recognition

echo ============================================
echo    Handwriting Recognition Program
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [OK] Python found
echo.

REM Install dependencies
echo Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    echo.
    pause
    exit /b 1
)

echo [OK] Dependencies installed
echo.

REM Prefer system Tesseract if present
if exist "C:\Program Files\Tesseract-OCR\tesseract.exe" (
    set "PATH=C:\Program Files\Tesseract-OCR;%PATH%"
    set "TESSDATA_PREFIX=C:\Program Files\Tesseract-OCR\tessdata"
    echo [OK] Tesseract found at C:\Program Files\Tesseract-OCR
) else (
    echo [WARN] Tesseract not found in default location; relying on PATH
)

echo.
echo [OK] Starting application...
echo.

REM Run the application
python handwriting_recognition.py

if errorlevel 1 (
    echo.
    echo [ERROR] Application crashed
    pause
)
