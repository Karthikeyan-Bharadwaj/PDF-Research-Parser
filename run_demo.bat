@echo off
REM Demo script for Windows to set up environment and run the PDF parser

echo ===================================
echo PDF Research Parser - Demo Script
echo ===================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3 is not installed. Please install Python 3.7 or higher.
    pause
    exit /b 1
)

echo Step 1: Creating virtual environment...
python -m venv venv

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat

echo Step 3: Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo Setup complete!
echo.

REM Check if sample PDF exists
if exist "sample_input\sample_research_paper.pdf" (
    echo Step 4: Running parser on sample PDF...
    python main.py --input sample_input\sample_research_paper.pdf --output sample_output\sample_research_paper.json --debug
    
    echo.
    echo ===================================
    echo Demo completed successfully!
    echo Check sample_output\sample_research_paper.json for results
    echo ===================================
) else (
    echo Sample PDF not found at sample_input\sample_research_paper.pdf
    echo.
    echo To run the parser manually:
    echo   python main.py --input your_pdf.pdf --output output.json
    echo.
    echo To run with debug mode:
    echo   python main.py --input your_pdf.pdf --output output.json --debug
)

echo.
echo To run tests:
echo   pytest tests\ -v
echo.
pause
