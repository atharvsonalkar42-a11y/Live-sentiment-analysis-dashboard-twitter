@echo off
title Twitter Sentiment Analysis Dashboard
color 0C
echo.
echo ========================================
echo  Twitter Sentiment Analysis Dashboard
echo ========================================
echo.
echo Starting WORKING dashboard with automatic fallback...
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

REM Change to script directory
cd /d "%~dp0"

REM Install all required dependencies
echo Installing required packages...
python -m pip install streamlit plotly pandas numpy tweepy --quiet

REM Start the WORKING dashboard
echo.
echo Starting WORKING Streamlit dashboard...
echo Dashboard will be available at: http://localhost:8501
echo Press Ctrl+C to stop the dashboard
echo.
echo FEATURES:
echo - Live Twitter data streaming (when API works)
echo - Automatic fallback to sample data
echo - Real-time sentiment analysis
echo - Beautiful red theme UI
echo - High-quality visualizations
echo.

python -m streamlit run working_streamlit_dashboard.py --server.port 8501 --server.address 0.0.0.0

pause
