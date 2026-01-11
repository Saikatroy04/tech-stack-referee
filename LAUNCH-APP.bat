@echo off
cd /d "%~dp0"

echo.
echo ========================================
echo   TECH STACK REFEREE - Starting...
echo ========================================
echo.

REM Check if backend is already running
echo Checking backend...
powershell -Command "try { Invoke-WebRequest -Uri 'http://localhost:5000/' -UseBasicParsing -TimeoutSec 1 | Out-Null ; Write-Host 'Backend already running!' -ForegroundColor Green } catch { Write-Host 'Starting backend...' -ForegroundColor Yellow ; Start-Process powershell -ArgumentList '-NoExit', '-Command', 'cd ''%~dp0'' ; .\.venv\Scripts\Activate.ps1 ; python app.py' -WindowStyle Normal ; Start-Sleep -Seconds 5 }"

echo.
echo Waiting for backend to be ready...
timeout /t 3 /nobreak >nul

echo.
echo Opening app in browser...
start "" "test-dynamic.html"

echo.
echo ========================================
echo   APP LAUNCHED!
echo ========================================
echo.
echo Backend is running in a separate window
echo The test page is now open in your browser
echo.
echo INSTRUCTIONS:
echo 1. Click "Test Backend" button
echo 2. Click "Send Test Data" button  
echo 3. Try "Test Custom Input" with different options
echo.
echo You will see the AI-generated comparison appear!
echo.
pause
