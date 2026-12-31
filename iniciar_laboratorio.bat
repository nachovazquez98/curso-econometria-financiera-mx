@echo off
rem Abre el laboratorio interactivo en el navegador (Windows). Haz doble clic en este archivo.
cd /d "%~dp0"
call scripts\instalar.bat || (pause & exit /b 1)
echo.
echo Abriendo el laboratorio en tu navegador...
echo Para cerrarlo, cierra esta ventana.
".venv\Scripts\python.exe" -m streamlit run laboratorio\app.py
pause
