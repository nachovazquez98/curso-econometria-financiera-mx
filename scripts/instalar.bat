@echo off
rem Crea el entorno aislado .venv e instala las dependencias. Solo hace algo la primera vez.
setlocal
cd /d "%~dp0.."

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "import streamlit, statsmodels, arch, sklearn" >nul 2>nul && exit /b 0
)

rem Prueba cada Python disponible hasta que uno cree bien el entorno
call :probar "py -3" && goto instalar
call :probar "python" && goto instalar
goto sinpython

:instalar
echo Instalando por primera vez. Necesita internet y tarda unos minutos.
echo Las siguientes veces abrira de inmediato.
".venv\Scripts\python.exe" -m pip install --upgrade pip --quiet
".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto error
echo Instalacion lista.
exit /b 0

:probar
set "PY=%~1"
%PY% -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul || exit /b 1
if exist ".venv" rmdir /s /q ".venv"
%PY% -m venv .venv >nul 2>nul || exit /b 1
".venv\Scripts\python.exe" -c "import encodings, ensurepip" >nul 2>nul || exit /b 1
exit /b 0

:sinpython
if exist ".venv" rmdir /s /q ".venv"
echo No se encontro un Python 3.10 o mas reciente que funcione.
echo Instalalo desde https://www.python.org/downloads/
echo IMPORTANTE: durante la instalacion marca la casilla "Add python.exe to PATH".
exit /b 1

:error
echo Ocurrio un error durante la instalacion. Revisa tu conexion a internet y vuelve a intentar.
echo Si el problema sigue, borra la carpeta .venv y vuelve a intentar.
exit /b 1
