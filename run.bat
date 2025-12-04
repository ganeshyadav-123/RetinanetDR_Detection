@echo off
REM Run script for Diabetic Retinopathy Detection Web Application (Windows)

echo ==========================================
echo Starting Retinopathy Detection Website
echo ==========================================

REM Check if virtual environment exists
if not exist venv (
    echo Virtual environment not found. Running setup...
    call setup.bat
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if model file exists
if not exist "..\final_dr_model_full.pt" (
    echo.
    echo ⚠ WARNING: Model file not found at ..\final_dr_model_full.pt
    echo Please ensure the model file is in the correct location.
    echo.
    set /p continue="Continue anyway? (y/n): "
    if /i not "%continue%"=="y" (
        exit /b 1
    )
)

echo.
echo Starting Flask application...
echo Application will be available at http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the application
python app.py
