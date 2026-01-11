@echo off
echo ========================================
echo Multi-Modal Prompt Refinement System
echo Starting Application...
echo ========================================
echo.

REM Check if .env exists
if not exist .env (
    echo [ERROR] .env file not found!
    echo Please run setup.bat first or create .env manually
    pause
    exit /b 1
)

REM Check if venv exists
if not exist venv (
    echo [ERROR] Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

echo Starting Backend Server...
start "Backend - Uvicorn" cmd /k "cd backend && ..\venv\Scripts\python.exe -m uvicorn main:app --reload"

timeout /t 3 /nobreak >nul

echo Starting Frontend Server...
start "Frontend - Vite" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo Application Started!
echo ========================================
echo Backend:  http://127.0.0.1:8000
echo Frontend: http://localhost:5173
echo ========================================
echo.
echo Press any key to stop all servers...
pause >nul

taskkill /FI "WindowTitle eq Backend - Uvicorn*" /T /F >nul 2>&1
taskkill /FI "WindowTitle eq Frontend - Vite*" /T /F >nul 2>&1

echo Servers stopped.
