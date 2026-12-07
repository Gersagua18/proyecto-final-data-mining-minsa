@echo off
setlocal
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "PYTHONPATH="
set "PYTHON_EXE=%~dp0.venv_modelo\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
if "%~1"=="" (
  "%PYTHON_EXE%" -B -u "%~dp0ejecutar_fases.py" --pausa
  if errorlevel 1 (
    pause
    exit /b 1
  )
  pause
  exit /b 0
)
"%PYTHON_EXE%" -B -u "%~dp0ejecutar_fases.py" %*
exit /b %ERRORLEVEL%
