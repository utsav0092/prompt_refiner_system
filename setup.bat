@echo off
echo ========================================
echo Multi-Modal Prompt Refinement System
echo Automated Setup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.12+ from https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js is not installed or not in PATH
    echo Please install Node.js 18+ from https://nodejs.org/
    pause
    exit /b 1
)

echo [1/5] Creating Python virtual environment...
if not exist venv (
    python -m venv venv
    echo Virtual environment created successfully!
) else (
    echo Virtual environment already exists, skipping...
)
echo.

echo [2/5] Installing Python dependencies...
call venv\Scripts\activate.bat
cd backend
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install Python dependencies
    pause
    exit /b 1
)
cd ..
echo Python dependencies installed successfully!
echo.

echo [3/5] Installing Node.js dependencies...
cd frontend
call npm install
if errorlevel 1 (
    echo [ERROR] Failed to install Node.js dependencies
    pause
    exit /b 1
)
cd ..
echo Node.js dependencies installed successfully!
echo.

echo [4/5] Checking .env file...
if not exist .env (
    echo [WARNING] .env file not found!
    echo Creating template .env file...
    (
        echo GROQ_API_KEY="your_groq_api_key_here"
        echo TESSERACT_PATH="C:/Program Files/Tesseract-OCR/tesseract.exe"
    ) > .env
    echo.
    echo [ACTION REQUIRED] Please edit .env file and add your:
    echo   1. Groq API key from https://console.groq.com/
    echo   2. Tesseract installation path
    echo.
) else (
    echo .env file exists!
)
echo.

echo [5/5] Setup complete!
echo.
echo ========================================
echo Next Steps:
echo ========================================
echo 1. Edit .env file with your API key and Tesseract path
echo 2. Run start.bat to launch the application
echo.
echo Or manually:
echo   Terminal 1: cd backend ^&^& python -m uvicorn main:app --reload
echo   Terminal 2: cd frontend ^&^& npm run dev
echo ========================================
echo.
pause
