# PDF Research Parser - Evaluation Notes

## Overview
This parser extracts structured metadata (title, authors, abstract, keywords) from research papers in PDF format using regex-based heuristics and text normalization techniques.

## Extraction Heuristics

### Title Detection
- **Method**: Identifies the first substantial text block (>10 characters) appearing before the "Abstract" header
- **Rationale**: Research papers typically follow a standard structure with title at the top
- **Limitations**: May fail with non-standard layouts or multi-column formats

### Author Detection
- **Method**: Extracts text between title and abstract, splits by delimiters (comma, "and", newline)
- **Email Extraction**: Uses regex pattern to identify email addresses
- **Filtering**: Removes institutional affiliations, numbers, and validates name length
- **Limitations**: 
  - May miss authors in complex multi-column layouts
  - Cannot reliably match emails to specific authors when multiple authors share affiliations
  - May incorrectly parse author names with special characters or non-Latin scripts

### Abstract Detection
- **Method**: Finds "Abstract" header (case-insensitive) and extracts text until next section header
- **Section Headers**: Looks for common headers like "Introduction", "Methods", "Results", "Keywords"
- **Fallback**: If no section header found, extracts next 1000 characters
- **Limitations**:
  - Assumes standard section naming conventions
  - May include extra text if section headers are non-standard

### Keywords Detection
- **Method**: Searches for "Keywords:" or "Index Terms:" labels followed by keyword list
- **Splitting**: Splits by comma, semicolon, bullet points, or "and"
- **Cleaning**: Removes special characters and filters short terms (<3 characters)
- **Limitations**:
  - Requires explicit keyword section
  - May miss keywords embedded in other sections
  - Cannot extract implicit keywords from content

## Text Normalization

### Hyphenation Fixing
- Detects and fixes word breaks across line boundaries (e.g., "com-\nputer" → "computer")
- Uses regex pattern: `(\w+)-\s*\n\s*(\w+)`

### Whitespace Normalization
- Converts all whitespace (spaces, tabs, newlines) to single spaces
- Strips leading and trailing whitespace

## Confidence Scoring

The parser provides confidence notes in the output metadata:
- Reports success/failure for each extraction component
- Counts number of authors and keywords found
- Indicates which PDF parser was used (pdfplumber or PyPDF2)

## Known Limitations

1. **Multi-column PDFs**: Parser processes text linearly and may jumble content from multiple columns
2. **Scanned PDFs**: Requires OCR preprocessing (not included)
3. **Non-standard formatting**: Works best with standard academic paper structure
4. **Special characters**: May have issues with mathematical symbols, equations, or non-Latin scripts
5. **Complex author lists**: Cannot reliably parse authors with multiple affiliations or complex formatting
6. **Implicit information**: Cannot extract information not explicitly labeled (e.g., publication date, journal name)

## Suggested Improvements

1. **Machine Learning**: Train a model to identify sections based on layout and content
2. **OCR Integration**: Add Tesseract support for scanned PDFs
3. **Layout Analysis**: Use pdfplumber's layout features to handle multi-column formats
4. **Confidence Scoring**: Implement numerical confidence scores for each field
5. **Additional Metadata**: Extract DOI, publication date, journal name, references
6. **Batch Processing**: Support processing multiple PDFs in one run
7. **Error Recovery**: More robust fallback strategies when primary extraction fails

## Testing Approach

The included tests verify:
- Parser initialization
- Output JSON structure and required keys
- Data type validation
- JSON serialization/deserialization

For comprehensive testing, run with various PDF formats:
- Single-column vs multi-column
- Different citation styles
- Various keyword formats
- Papers with/without explicit sections

## Performance Considerations

- **pdfplumber** (primary): Better text extraction quality, slower
- **PyPDF2** (fallback): Faster but may miss formatting details
- Processing time: ~1-3 seconds per paper (depends on PDF size and complexity)
- Memory usage: Minimal (entire PDF text loaded into memory)

## Conclusion

This parser provides a solid baseline for extracting structured metadata from research papers using rule-based heuristics. It works well for standard academic papers but may require enhancements for production use with diverse PDF formats.
