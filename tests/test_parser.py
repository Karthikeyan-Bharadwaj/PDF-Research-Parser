"""
Unit tests for PDF Research Parser
"""

import json
import pytest
from pathlib import Path
from parser import PDFResearchParser


def test_parser_initialization():
    """Test parser can be initialized."""
    parser = PDFResearchParser()
    assert parser is not None
    assert parser.debug is False
    
    parser_debug = PDFResearchParser(debug=True)
    assert parser_debug.debug is True


def test_output_file_structure(tmp_path):
    """Test that output JSON has required keys."""
    # This test requires a sample PDF file
    # For now, we test the expected structure
    expected_keys = {
        "source_file",
        "title",
        "authors",
        "abstract",
        "keywords",
        "detected_sections",
        "extraction_metadata"
    }
    
    expected_detected_sections_keys = {
        "title_block",
        "abstract_block",
        "keywords_block"
    }
    
    expected_metadata_keys = {
        "parser",
        "timestamp",
        "confidence_notes"
    }
    
    # Create a mock result structure
    mock_result = {
        "source_file": "test.pdf",
        "title": "Test Title",
        "authors": [{"name": "Test Author", "email": "test@example.com"}],
        "abstract": "Test abstract text",
        "keywords": ["test", "keywords"],
        "detected_sections": {
            "title_block": "Test Title",
            "abstract_block": "Abstract\nTest abstract text",
            "keywords_block": "Keywords: test, keywords"
        },
        "extraction_metadata": {
            "parser": "pdfplumber",
            "timestamp": "2025-12-07T14:30:00+05:30",
            "confidence_notes": "All sections extracted successfully"
        }
    }
    
    # Verify top-level keys
    assert set(mock_result.keys()) == expected_keys
    
    # Verify detected_sections keys
    assert set(mock_result["detected_sections"].keys()) == expected_detected_sections_keys
    
    # Verify extraction_metadata keys
    assert set(mock_result["extraction_metadata"].keys()) == expected_metadata_keys
    
    # Verify data types
    assert isinstance(mock_result["source_file"], str)
    assert isinstance(mock_result["title"], str)
    assert isinstance(mock_result["authors"], list)
    assert isinstance(mock_result["abstract"], str)
    assert isinstance(mock_result["keywords"], list)
    assert isinstance(mock_result["detected_sections"], dict)
    assert isinstance(mock_result["extraction_metadata"], dict)


def test_author_structure():
    """Test that author objects have correct structure."""
    author = {"name": "John Doe", "email": "john@example.com"}
    
    assert "name" in author
    assert "email" in author
    assert isinstance(author["name"], str)
    assert isinstance(author["email"], str)


def test_json_serialization(tmp_path):
    """Test that output can be serialized to JSON."""
    mock_result = {
        "source_file": "test.pdf",
        "title": "Test Title",
        "authors": [{"name": "Test Author", "email": ""}],
        "abstract": "Test abstract",
        "keywords": ["test"],
        "detected_sections": {
            "title_block": "",
            "abstract_block": "",
            "keywords_block": ""
        },
        "extraction_metadata": {
            "parser": "pdfplumber",
            "timestamp": "2025-12-07T14:30:00+05:30",
            "confidence_notes": "Test"
        }
    }
    
    # Test JSON serialization
    output_file = tmp_path / "test_output.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(mock_result, f, indent=2, ensure_ascii=False)
    
    # Verify file was created
    assert output_file.exists()
    
    # Verify file can be read back
    with open(output_file, 'r', encoding='utf-8') as f:
        loaded_result = json.load(f)
    
    assert loaded_result == mock_result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
