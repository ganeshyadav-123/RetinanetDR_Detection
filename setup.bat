@echo off
REM Setup script for Diabetic Retinopathy Detection Web Application (Windows)

echo ==========================================
echo Setting up Retinopathy Detection Website
echo ==========================================

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ %PYTHON_VERSION%

REM Create virtual environment
echo.
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

REM Create necessary directories
echo.
echo Creating necessary directories...
if not exist uploads mkdir uploads
if not exist logs mkdir logs

REM Copy environment file
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo ⚠ Please edit .env file with your configuration
)

echo.
echo ==========================================
echo ✓ Setup complete!
echo ==========================================
echo.
echo To start the application, run:
echo   run.bat
echo.
echo The application will be available at:
echo   http://localhost:5000
echo.
pause
