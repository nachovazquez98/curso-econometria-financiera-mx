@echo off
rem Abre los notebooks del curso en JupyterLab (Windows). Haz doble clic en este archivo.
cd /d "%~dp0"
call scripts\instalar.bat || (pause & exit /b 1)
echo.
echo Abriendo JupyterLab en tu navegador...
echo Para cerrarlo, cierra esta ventana.
".venv\Scripts\python.exe" -m jupyter lab notebooks
pause
