@echo off
REM Setup script for Windows
echo Creating virtual environment...
python -m venv venv

echo.
echo Virtual environment created!
echo.
echo To activate the virtual environment, run:
echo   venv\Scripts\Activate.ps1
echo.
echo Then install dependencies:
echo   pip install -r requirements.txt
echo.
echo Finally, run the application:
echo   python run.py
echo.

