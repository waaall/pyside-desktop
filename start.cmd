@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" showcase\main.py
) else (
  py -3.12 showcase\main.py
)
if errorlevel 1 pause
