@echo off
echo ======================================
echo      Starting FinBot Application
echo ======================================
echo.

echo [1/4] Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python not found. Please install Python 3.11+
    pause
    exit /b 1
)

echo [2/4] Checking Node.js installation...
node --version
if %errorlevel% neq 0 (
    echo ERROR: Node.js not found. Please install Node.js 18+
    pause
    exit /b 1
)

echo [3/4] Starting Backend Server...
start "FinBot Backend" cmd /k "cd backend && python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000"

echo Waiting for backend to start...
timeout /t 5 /nobreak >nul

echo [4/4] Starting Frontend Server...
start "FinBot Frontend" cmd /k "cd frontend && npm start"

echo.
echo ======================================
echo       FinBot is Starting Up!
echo ======================================
echo.
echo Backend API: http://127.0.0.1:8000
echo API Documentation: http://127.0.0.1:8000/docs
echo Frontend Application: http://127.0.0.1:3000
echo.
echo Press Ctrl+C in server windows to stop
echo Close this window when done
echo.
pause
