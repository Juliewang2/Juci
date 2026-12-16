@echo off
rem Install Juci on Windows: it runs inside WSL, and `mend` becomes a command for PowerShell and cmd.
rem Double-click this file, or run it from a terminal. Run it again to update.
setlocal
title Juci installer

where wsl >nul 2>nul
if errorlevel 1 goto :nowsl
wsl -e true >nul 2>nul
if errorlevel 1 goto :nodistro

echo Installing Juci inside WSL...
wsl --cd "%~dp0." -e bash ./install.sh %*
if errorlevel 1 goto :failed

for /f "usebackq delims=" %%h in (`wsl -e sh -c "printf %%s ${JUCI_HOME:-$HOME/.local/share/juci}"`) do set "JUCI_LINUX_HOME=%%h"
if not defined JUCI_CMD_DIR set "JUCI_CMD_DIR=%LOCALAPPDATA%\Microsoft\WindowsApps"
> "%JUCI_CMD_DIR%\mend.cmd" echo @wsl.exe --cd "%%CD%%" -e %JUCI_LINUX_HOME%/venv/bin/mend %%*

echo.
echo Done. Open a new PowerShell or cmd window, go to a project folder, and type:  mend
goto :end

:nowsl
echo Juci needs WSL (Windows Subsystem for Linux).
echo Open PowerShell as administrator, run:  wsl --install
echo restart the computer, then run this installer again.
goto :failed

:nodistro
echo WSL is installed but has no Linux distribution yet.
echo Open PowerShell and run:  wsl --install -d Ubuntu
echo then run this installer again.
goto :failed

:failed
echo.
echo Installation did not finish.
pause
exit /b 1

:end
pause
endlocal
