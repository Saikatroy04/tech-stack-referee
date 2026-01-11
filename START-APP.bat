@echo off
cls
echo.
echo ========================================
echo    AWS Tech Stack Referee
echo    STARTING DYNAMIC APP
echo ========================================
echo.

REM Start backend in a new window
echo [1/2] Starting Backend Server...
start "Backend Server" /MIN cmd /c "cd /d "%~dp0" && python app.py"
timeout /t 3 /nobreak >nul

echo [2/2] Opening Frontend in Browser...
start "" "%~dp0index.html"

echo.
echo ========================================
echo    APP IS RUNNING!
echo ========================================
echo.
echo The backend is running in a minimized window.
echo Your browser should open automatically.
echo.
echo TO TEST THE DYNAMIC APP:
echo 1. Fill ALL form fields
echo 2. Click "Generate Comparison"
echo 3. Watch results appear dynamically!
echo.
echo To stop: Close the "Backend Server" window
echo.
pause
