@echo off
echo ========================================
echo   Tech Stack Referee - Quick Start
echo ========================================
echo.

REM Check if API key is configured
python -c "from dotenv import load_dotenv; import os; load_dotenv(); key = os.getenv('OPENAI_API_KEY'); exit(0 if key and not key.startswith('your_') else 1)"

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] API key not configured!
    echo.
    echo Please follow these steps:
    echo 1. Get an OpenAI API key from: https://platform.openai.com/api-keys
    echo 2. Open .env file in this folder
    echo 3. Replace 'your_openai_api_key_here' with your actual key
    echo 4. Run this script again
    echo.
    pause
    exit /b 1
)

echo [OK] API key configured!
echo.
echo Starting Flask backend on http://localhost:5000
echo.
echo ========================================
echo   KEEP THIS WINDOW OPEN
echo   Press Ctrl+C to stop the server
echo ========================================
echo.

REM Start Flask backend
python app.py
