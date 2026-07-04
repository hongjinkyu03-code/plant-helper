@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py app.py
) else (
    "C:\Users\hongj\AppData\Local\Python\pythoncore-3.14-64\python.exe" app.py
)
pause
