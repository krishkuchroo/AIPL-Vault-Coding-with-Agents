@echo off
REM ---- Double-click this to open THE VAULT (Windows) ----
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py vault_ui.py
) else (
    python vault_ui.py
)
echo.
echo The vault window has closed.
pause
