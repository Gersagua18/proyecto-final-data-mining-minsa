@echo off
setlocal
set "PYTHONPATH="
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUTF8=1"
set "PYTHON_EXE=%~dp0..\.venv_modelo\Scripts\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
if "%~1"=="" (
  "%PYTHON_EXE%" -B "%~dp0programacion\consultar_modelo.py" --interactivo
) else (
  "%PYTHON_EXE%" -B "%~dp0programacion\consultar_modelo.py" %*
)
set "RESULT=%ERRORLEVEL%"
if not "%RESULT%"=="0" pause
exit /b %RESULT%
