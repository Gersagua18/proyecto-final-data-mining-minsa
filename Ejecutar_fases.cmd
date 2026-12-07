@echo off
setlocal
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "PYTHONPATH="
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHON_EXE=%LOCALAPPDATA%\MINSA_Pronosticos\entorno\Scripts\python.exe"
if not exist "%PYTHON_EXE%" (
  echo Primero ejecuta Instalar_dependencias.cmd en la carpeta principal.
  pause
  exit /b 1
)
if "%~1"=="" (
  "%PYTHON_EXE%" -B -u "%~dp0ejecutar_fases.py" --pausa
  pause
  exit /b
)
"%PYTHON_EXE%" -B -u "%~dp0ejecutar_fases.py" %*
exit /b %ERRORLEVEL%
