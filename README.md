# PDF Research Parser

A Python-based tool for extracting structured metadata from research papers in PDF format. This parser identifies and extracts key information including title, authors, abstract, and keywords from academic papers.

## Features

- Extracts title, authors, abstract, and keywords from research PDFs
- Supports multiple PDF parsing libraries (pdfplumber with PyPDF2 fallback)
- Regex-based section detection with text normalization
- JSON output format for easy integration
- Debug mode for troubleshooting extraction issues
- Email detection for author contact information

## Project Structure

```
.
├── main.py                          # Main entry point script
├── parser/                          # Parser package
│   ├── __init__.py                 # Package initialization
│   ├── pdf_parser.py               # Core PDF parsing logic
│   ├── regex_patterns.py           # Centralized regex patterns with comments
│   └── utils.py                    # Helper functions (text normalization, etc.)
├── tests/                           # Unit tests
│   └── test_parser.py              # Parser tests with pytest
├── sample_input/                    # Sample input PDFs
│   └── sample_research_paper.pdf   # Example research paper (add your own)
├── sample_output/                   # Sample output JSON files
│   └── sample_research_paper.json  # Example output
├── requirements.txt                 # Python dependencies
├── run_demo.sh                      # Demo script to setup and run parser
├── README.md                        # This file
├── README_evaluation.md             # Evaluation notes for reviewers
└── LICENSE                          # MIT License
```

## Installation

Create a virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### Quick Start with Demo Script

Run the demo script to automatically set up the environment and test the parser:

```bash
# On Linux/Mac
chmod +x run_demo.sh
./run_demo.sh

# On Windows (use Git Bash or WSL)
bash run_demo.sh
```

### Manual Usage

Basic usage:
```bash
python main.py --input sample_input/sample_research_paper.pdf --output sample_output/output.json
```

With debug mode enabled:
```bash
python main.py --input sample_input/sample_research_paper.pdf --output sample_output/output.json --debug
```

### Running Tests

```bash
pytest tests/ -v
```

### Command-line Arguments

- `--input`: Path to the input PDF file (required)
- `--output`: Path to the output JSON file (required)
- `--debug`: Enable debug mode to see extraction details (optional)

## Output Format

The parser generates a JSON file with the following structure:

```json
{
  "source_file": "sample_research_paper.pdf",
  "title": "Predicting Kidney Damage in Hypertensive Patients Using Machine Learning",
  "authors": [
    {
      "name": "Dr. Siddique Ibrahim S P",
      "email": "siddique.ibrahim@vitap.ac.in"
    },
    {
      "name": "Venkata Suhas B",
      "email": "suhas.22bce8332@vitapstudent.ac.in"
    },
    {
      "name": "Karthikeyan Bharadwaj S",
      "email": "karthikeyan.22bce9112@vitapstudent.ac.in"
    }
  ],
  "abstract": "This research explores the complex relationship between hypertension, adrenal function, and renal health to enhance early detection of kidney damage...",
  "keywords": [
    "hypertension",
    "kidney damage",
    "machine learning",
    "adrenal hormones",
    "renal biomarkers"
  ],
  "detected_sections": {
    "title_block": "Predicting Kidney Damage in Hypertensive Patients Using Machine Learning",
    "abstract_block": "Abstract—This research explores the complex relationship...",
    "keywords_block": "Keywords: hypertension, kidney damage, machine learning..."
  },
  "extraction_metadata": {
    "parser": "pdfplumber",
    "timestamp": "2025-12-07T19:48:51+05:30",
    "confidence_notes": "Title extracted successfully; Found 5 author(s); Abstract extracted successfully; Found 7 keyword(s)"
  }
}
```

## How It Works

1. **PDF Text Extraction**: Uses pdfplumber (primary) or PyPDF2 (fallback) to extract raw text from each page
2. **Text Normalization**: Cleans whitespace, fixes hyphenation across line breaks
3. **Section Detection**: Uses regex patterns to identify:
   - Title: First meaningful text block before abstract
   - Authors: Lines following title, parsed for names and emails
   - Abstract: Text between "Abstract" header and next section
   - Keywords: Terms following "Keywords:" or "Index Terms:" labels
4. **JSON Output**: Structures extracted data with metadata and confidence notes

## Limitations

- **Multi-column layouts**: May struggle with complex two-column PDF formats
- **Scanned PDFs**: Requires OCR preprocessing (not included)
- **Non-standard formatting**: Works best with standard academic paper structure
- **Image-based text**: Cannot extract text from images or figures
- **Special characters**: May have issues with mathematical symbols or non-Latin scripts
- **Inconsistent headers**: Relies on common section headers (Abstract, Keywords, etc.)

## Suggestions for Improvements

- Add OCR support using Tesseract for scanned PDFs
- Implement machine learning-based section detection
- Add support for extracting references and citations
- Handle multi-column layouts more intelligently
- Extract additional metadata (publication date, DOI, journal name)
- Add support for batch processing multiple PDFs
- Implement confidence scoring for each extracted field
- Add GUI interface for easier use

## License

MIT License - see LICENSE file for details
