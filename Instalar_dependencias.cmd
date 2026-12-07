@echo off
setlocal
set "PYTHONUTF8=1"
set "PYTHON_EXE=%LOCALAPPDATA%\MINSA_Pronosticos\entorno\Scripts\python.exe"
if not exist "%PYTHON_EXE%" (
  python -m venv "%LOCALAPPDATA%\MINSA_Pronosticos\entorno"
  if errorlevel 1 (
    echo Instala Python 3.9 a 3.12 y habilita su acceso desde la terminal.
    pause
    exit /b 1
  )
)
"%PYTHON_EXE%" -m pip install -r "%~dp0dependencias.in"
if errorlevel 1 (
  echo No se pudo completar la instalacion. Revisa Python y la conexion.
  pause
  exit /b 1
)
echo Instalacion terminada. Abre Ejecutar_fases.cmd.
pause
