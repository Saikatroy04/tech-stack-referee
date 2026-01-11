@echo off
echo.
echo ========================================
echo   STARTING AWS DEPLOYMENT REFEREE
echo ========================================
echo.

cd /d "%~dp0"

REM Start backend in a new window
echo Starting Backend Server...
start "Backend Server - DO NOT CLOSE" cmd /k "cd /d "%~dp0" && .venv\Scripts\activate && python app.py"

REM Wait for backend to start
echo Waiting for backend to initialize...
timeout /t 5 /nobreak >nul

REM Open the app in browser
echo Opening app in browser...
start "" "index.html"

echo.
echo ========================================
echo   APP IS RUNNING!
echo ========================================
echo.
echo IMPORTANT: DO NOT CLOSE the "Backend Server" window!
echo.
echo The app is now open in your browser.
echo Fill the form and click "Generate Comparison"
echo.
echo You will see alert messages showing the progress.
echo.
pause
