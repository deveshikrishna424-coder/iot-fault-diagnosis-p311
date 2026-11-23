@echo off
setlocal enabledelayedexpansion
title Upload P_311 to Deveshi Krishna GitHub & Streamlit
cd /d "%~dp0"

echo =======================================================================
echo   P_311: Upload to Deveshi Krishna GitHub (deveshikrishna424@gmail.com)
echo =======================================================================
echo.
echo Make sure you have created an empty repository on GitHub first!
echo (e.g. https://github.com/new -> name it: iot-fault-diagnosis-p311)
echo.

set /p GH_USER="Enter your GitHub Username: "
if "%GH_USER%"=="" (
    echo [ERROR] Username cannot be empty!
    pause
    exit /b 1
)

set /p REPO_NAME="Enter Repository Name (default: iot-fault-diagnosis-p311): "
if "%REPO_NAME%"=="" set REPO_NAME=iot-fault-diagnosis-p311

echo.
echo Token can be generated at: https://github.com/settings/tokens/new (check 'repo' scope)
set /p GH_TOKEN="Enter GitHub Personal Access Token (starts with ghp_...): "
if "%GH_TOKEN%"=="" (
    echo [ERROR] Token cannot be empty!
    pause
    exit /b 1
)

echo.
echo =======================================================================
echo Configuring git remote to https://github.com/%GH_USER%/%REPO_NAME%.git ...
echo =======================================================================

git remote set-url origin https://%GH_TOKEN%@github.com/%GH_USER%/%REPO_NAME%.git

echo.
echo Pushing code and SRS reports to GitHub...
git push -u origin main --force

if %ERRORLEVEL% EQU 0 (
    echo.
    echo =======================================================================
    echo  [SUCCESS] All files and SRS reports pushed to GitHub successfully!
    echo =======================================================================
    REM Sanitize remote URL
    git remote set-url origin https://github.com/%GH_USER%/%REPO_NAME%.git
    echo.
    echo Opening Streamlit Cloud deployment page in your browser...
    start https://share.streamlit.io/deploy?repository=%GH_USER%/%REPO_NAME%&branch=main&mainModule=streamlit_app.py
) else (
    echo.
    echo =======================================================================
    echo  [FAILED] Push encountered an error. Please verify:
    echo   1. The repository '%REPO_NAME%' exists on account '%GH_USER%'.
    echo   2. Your token has the 'repo' scope checked.
    echo =======================================================================
    REM Sanitize remote URL
    git remote set-url origin https://github.com/%GH_USER%/%REPO_NAME%.git
)

echo.
pause
