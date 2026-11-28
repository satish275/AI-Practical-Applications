@echo off
setlocal
cd /d "%~dp0"
where python >nul 2>&1
if %errorlevel%==0 (
  set "PYTHON_CMD=python"
) else (
  where py >nul 2>&1
  if %errorlevel%==0 (
    set "PYTHON_CMD=py -3"
  ) else (
    echo Python 3.10 or newer was not found. Install Python and enable PATH.
    pause
    exit /b 1
  )
)
%PYTHON_CMD% -m pip install -r requirements.txt
if errorlevel 1 (
  echo Dependency installation failed. Check your Internet connection.
  pause
  exit /b 1
)
%PYTHON_CMD% -m streamlit run app.py
pause
