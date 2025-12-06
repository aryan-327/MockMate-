@echo off
echo ============================================
echo   MockMate Interview Platform - Quick Start
echo ============================================
echo.

REM Check if MySQL is running
echo Checking MySQL status...
sc query MySQL80 | find "RUNNING" >nul
if %errorlevel% neq 0 (
    echo MySQL is not running. Attempting to start...
    net start MySQL80
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Could not start MySQL service.
        echo Please start MySQL manually:
        echo   - Open XAMPP/WAMP Control Panel, or
        echo   - Run: net start MySQL
        echo.
        pause
        exit /b 1
    )
)
echo MySQL is running!
echo.

echo Starting MockMate application...
echo.
echo The application will open at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
echo ============================================
echo.

python app.py

pause
