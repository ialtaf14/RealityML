@echo off
title NovaReality - Ultra-Premium AI Feasibility Suite
cls

echo ======================================================================
echo              ✨ NovaReality: Ultra-Premium AI Suite                   
echo ======================================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not found in system PATH.
    echo Please install Python 3.10+ and make sure to check "Add Python to PATH".
    echo.
    pause
    exit /b 1
)

:: Check core requirements
python -c "import streamlit, fastapi, pandas, sklearn, fpdf" >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] Required dependencies not detected. Installing dependencies now...
    echo.
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install dependencies. Please check your internet connection or Python environment.
        pause
        exit /b 1
    )
    echo [SUCCESS] Dependencies installed successfully!
    echo.
)

:MENU
echo Please select an option to launch:
echo.
echo  [1] Launch Full Suite (Streamlit UI + FastAPI Backend) [RECOMMENDED]
echo  [2] Launch Streamlit UI Only (http://localhost:8501)
echo  [3] Launch FastAPI API Backend Only (http://localhost:8000/docs)
echo  [4] Install / Reinstall Dependencies (requirements.txt)
echo  [5] Exit
echo.
set /p choice="Enter option [1-5] (default is 1): "

if "%choice%"=="" set choice=1
if "%choice%"=="1" goto LAUNCH_FULL
if "%choice%"=="2" goto LAUNCH_UI
if "%choice%"=="3" goto LAUNCH_API
if "%choice%"=="4" goto INSTALL_REQ
if "%choice%"=="5" goto END

echo [INVALID] Invalid choice. Please try again.
echo.
goto MENU

:LAUNCH_FULL
echo.
echo [1/2] Starting FastAPI Backend on http://localhost:8000 ...
start "NovaReality API Backend" cmd /k "python -m uvicorn main:app --port 8000 --reload"
echo [2/2] Starting Streamlit Dashboard...
python -m streamlit run ui/main.py
goto END

:LAUNCH_UI
echo.
echo Starting Streamlit Dashboard...
python -m streamlit run ui/main.py
goto END

:LAUNCH_API
echo.
echo Starting FastAPI API Backend on http://localhost:8000 ...
python -m uvicorn main:app --port 8000 --reload
goto END

:INSTALL_REQ
echo.
echo Installing dependencies from requirements.txt...
pip install -r requirements.txt
echo.
echo [DONE] Dependency installation attempt complete.
echo.
pause
goto MENU

:END
pause
