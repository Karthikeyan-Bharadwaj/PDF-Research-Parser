#!/bin/bash
# Demo script to set up environment and run the PDF parser

echo "==================================="
echo "PDF Research Parser - Demo Script"
echo "==================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

echo "Step 1: Creating virtual environment..."
python3 -m venv venv

echo "Step 2: Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows
    source venv/Scripts/activate
else
    # Linux/Mac
    source venv/bin/activate
fi

echo "Step 3: Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "Setup complete!"
echo ""

# Check if sample PDF exists
if [ -f "sample_input/sample_research_paper.pdf" ]; then
    echo "Step 4: Running parser on sample PDF..."
    python main.py --input sample_input/sample_research_paper.pdf --output sample_output/sample_research_paper.json --debug
    
    echo ""
    echo "==================================="
    echo "Demo completed successfully!"
    echo "Check sample_output/sample_research_paper.json for results"
    echo "==================================="
else
    echo "Sample PDF not found at sample_input/sample_research_paper.pdf"
    echo ""
    echo "To run the parser manually:"
    echo "  python main.py --input <your_pdf.pdf> --output output.json"
    echo ""
    echo "To run with debug mode:"
    echo "  python main.py --input <your_pdf.pdf> --output output.json --debug"
fi

echo ""
echo "To run tests:"
echo "  pytest tests/ -v"
