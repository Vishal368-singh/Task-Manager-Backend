@echo off
REM Task Manager Backend Setup Script for Windows

echo ================================
echo Task Manager Backend Setup
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    exit /b 1
)

echo [OK] Python is installed

REM Check if virtual environment exists
if not exist "py-env" (
    echo Creating virtual environment...
    python -m venv py-env
) else (
    echo [OK] Virtual environment already exists
)

REM Activate virtual environment
echo Activating virtual environment...
call py-env\Scripts\activate.bat

REM Install/upgrade dependencies
echo Installing dependencies...
pip install --upgrade pip
pip install -r requirement.txt

REM Create .env if it doesn't exist
if not exist ".env" (
    echo Creating .env file from .env.example...
    copy .env.example .env
    echo [!] Please update .env with your database credentials
)

echo.
echo ================================
echo Setup Complete!
echo ================================
echo.
echo Next steps:
echo 1. Update .env file with your PostgreSQL credentials
echo 2. Run: docker-compose up -d (to start PostgreSQL)
echo 3. Run: python main.py (to start the server)
echo 4. Visit: http://localhost:8000/docs
echo.
pause
