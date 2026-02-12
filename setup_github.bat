@echo off
REM AstroImageCreator - GitHub Upload Setup Script (Windows)
REM This script automates the process of uploading your project to GitHub

echo =========================================
echo AstroImageCreator - GitHub Setup
echo =========================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo Error: Git is not installed.
    echo Please install Git first: https://git-scm.com/downloads
    pause
    exit /b 1
)

echo Git is installed
echo.

REM Get user information
set /p USERNAME="Enter your GitHub username (default: donelledge): "
if "%USERNAME%"=="" set USERNAME=donelledge

set /p REPO_NAME="Enter repository name (default: AstroImageCreator): "
if "%REPO_NAME%"=="" set REPO_NAME=AstroImageCreator

echo.
echo Configuration:
echo   Username: %USERNAME%
echo   Repository: %REPO_NAME%
echo   URL: https://github.com/%USERNAME%/%REPO_NAME%
echo.

set /p CONFIRM="Is this correct? (y/n): "
if /i not "%CONFIRM%"=="y" (
    echo Setup cancelled.
    pause
    exit /b 0
)

echo.
echo =========================================
echo Setting up Git repository...
echo =========================================
echo.

REM Initialize git if not already initialized
if not exist ".git" (
    echo Initializing Git repository...
    git init
    echo Git initialized
) else (
    echo Git repository already exists
)

REM Add all files
echo Adding files to Git...
git add .
echo Files added

REM Commit
echo Creating initial commit...
git commit -m "Initial commit: GalSim synthetic astronomical image generator for StarNet training"
if errorlevel 1 (
    echo No changes to commit or commit failed
)

REM Set main branch
echo Setting main branch...
git branch -M main
echo Branch set to main

REM Add remote
set REMOTE_URL=https://github.com/%USERNAME%/%REPO_NAME%.git
echo Adding remote origin...
git remote remove origin >nul 2>&1
git remote add origin %REMOTE_URL%
echo Remote configured: %REMOTE_URL%

echo.
echo =========================================
echo Ready to push to GitHub!
echo =========================================
echo.
echo IMPORTANT: Before pushing, make sure:
echo 1. You've created the repository on GitHub.com
echo 2. The repository name matches: %REPO_NAME%
echo.
echo To create the repository:
echo   1. Go to https://github.com/new
echo   2. Repository name: %REPO_NAME%
echo   3. Choose Public or Private
echo   4. DO NOT initialize with README
echo   5. Click 'Create repository'
echo.
echo If prompted for credentials:
echo   Username: %USERNAME%
echo   Password: Use a Personal Access Token (not password)
echo.
echo To create a token:
echo   https://github.com/settings/tokens
echo.

set /p PUSH_NOW="Would you like to push now? (y/n): "
if /i "%PUSH_NOW%"=="y" (
    echo.
    echo Pushing to GitHub...
    git push -u origin main
    
    if errorlevel 1 (
        echo.
        echo Push failed. Common issues:
        echo   1. Repository doesn't exist on GitHub yet
        echo   2. Authentication failed (need Personal Access Token)
        echo   3. Network connection issue
        echo.
        echo Try again with: git push -u origin main
    ) else (
        echo.
        echo =========================================
        echo SUCCESS! Repository uploaded!
        echo =========================================
        echo.
        echo View your repository at:
        echo   https://github.com/%USERNAME%/%REPO_NAME%
        echo.
    )
) else (
    echo.
    echo Setup complete! When ready to push, run:
    echo   git push -u origin main
)

echo.
echo =========================================
echo Next Steps:
echo =========================================
echo.
echo 1. Go to: https://github.com/%USERNAME%/%REPO_NAME%
echo 2. Add topics: astronomy, astrophotography, galsim, machine-learning
echo 3. Add description in 'About' section
echo 4. Share with the community!
echo.
echo Happy coding! 
echo.
pause
