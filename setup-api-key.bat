@echo off
echo.
echo ================================
echo  AWS Deployment Referee Setup
echo ================================
echo.
echo Opening .env file for configuration...
echo.
echo Please add your OpenAI API key:
echo   OPENAI_API_KEY=sk-your-actual-key-here
echo.
echo Get your key from: https://platform.openai.com/api-keys
echo.
pause

notepad .env
