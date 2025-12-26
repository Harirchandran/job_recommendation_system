@echo off
REM Job Recommendation System - Windows Setup Script
REM Run this file to set up a fresh instance of the project

echo ========================================
echo Job Recommendation System - Fresh Setup
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo [1/7] Creating virtual environment...
python -m venv venv

echo.
echo [2/7] Installing dependencies...
venv\Scripts\pip install Django pdfminer.six python-docx --quiet

echo.
echo [3/7] Removing old database (if exists)...
if exist db.sqlite3 del db.sqlite3 >nul 2>&1

echo.
echo [4/7] Creating fresh migrations...
venv\Scripts\python manage.py makemigrations core_app --verbosity 0

echo.
echo [5/7] Applying migrations...
venv\Scripts\python manage.py migrate --verbosity 0

echo.
echo [6/7] Creating admin user...
echo.
echo Please create an admin account:
venv\Scripts\python manage.py createsuperuser

echo.
echo [7/7] Setup complete!
echo.
echo ========================================
echo SETUP SUCCESSFUL!
echo ========================================
echo.
echo To run the server:
echo   venv\Scripts\activate
echo   python manage.py runserver
echo.
echo Access URLs:
echo   Homepage:  http://127.0.0.1:8000/
echo   Admin:     http://127.0.0.1:8000/admin/
echo   Register:  http://127.0.0.1:8000/register/candidate/
echo.
pause
