#!/usr/bin/env python3
"""
PDF Research Parser
Extracts title, authors, abstract, and keywords from research papers in PDF format.
"""

import argparse
import json
import sys
from pathlib import Path

from parser import PDFResearchParser

try:
    import pdfplumber
    PDFPLUMBER_AVAILABLE = True
except ImportError:
    PDFPLUMBER_AVAILABLE = False

try:
    import PyPDF2
    PYPDF2_AVAILABLE = True
except ImportError:
    PYPDF2_AVAILABLE = False


def check_dependencies():
    """Check if required dependencies are available."""
    if not PDFPLUMBER_AVAILABLE and not PYPDF2_AVAILABLE:
        print("ERROR: No PDF parser available. Please install pdfplumber or PyPDF2:")
        print("  pip install pdfplumber PyPDF2")
        sys.exit(1)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Extract metadata from research paper PDFs"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to input PDF file"
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to output JSON file"
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug mode"
    )
    
    args = parser.parse_args()
    
    # Check dependencies
    check_dependencies()
    
    try:
        # Parse PDF
        pdf_parser = PDFResearchParser(debug=args.debug)
        result = pdf_parser.parse(args.input)
        
        # Write output
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f"Successfully parsed {args.input}")
        print(f"Output written to {args.output}")
        
        if args.debug:
            print("\n[DEBUG] Extraction summary:")
            print(f"  Title: {result['title'][:50]}..." if result['title'] else "  Title: Not found")
            print(f"  Authors: {len(result['authors'])}")
            print(f"  Abstract: {len(result['abstract'])} chars")
            print(f"  Keywords: {len(result['keywords'])}")
        
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        if args.debug:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
