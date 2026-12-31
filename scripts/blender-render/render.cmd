@echo off
python "%~dp0render.py" %*
if errorlevel 1 (
    pause
    exit /b 1
)
