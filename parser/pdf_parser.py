"""
PDF Research Parser - Main parsing logic
"""

import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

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

from .regex_patterns import (
    EMAIL_PATTERN,
    AUTHOR_DELIMITERS,
    AFFILIATION_KEYWORDS,
    ABSTRACT_HEADER,
    NEXT_SECTION_HEADERS,
    KEYWORDS_HEADER,
    KEYWORD_DELIMITERS,
    TITLE_BEFORE_ABSTRACT
)
from .utils import normalize_text, clean_author_name, is_valid_author_name


class PDFResearchParser:
    """Parser for extracting structured metadata from research PDFs."""
    
    def __init__(self, debug: bool = False):
        self.debug = debug
        self.parser_used = None
        
    def extract_text_pdfplumber(self, pdf_path: str) -> str:
        """Extract text using pdfplumber."""
        text = ""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            self.parser_used = "pdfplumber"
            if self.debug:
                print(f"[DEBUG] Extracted {len(text)} characters using pdfplumber")
        except Exception as e:
            if self.debug:
                print(f"[DEBUG] pdfplumber failed: {e}")
            raise
        return text
    
    def extract_text_pypdf2(self, pdf_path: str) -> str:
        """Extract text using PyPDF2 as fallback."""
        text = ""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            self.parser_used = "PyPDF2"
            if self.debug:
                print(f"[DEBUG] Extracted {len(text)} characters using PyPDF2")
        except Exception as e:
            if self.debug:
                print(f"[DEBUG] PyPDF2 failed: {e}")
            raise
        return text
    
    def extract_text(self, pdf_path: str) -> str:
        """Extract text from PDF using available parser."""
        if PDFPLUMBER_AVAILABLE:
            try:
                return self.extract_text_pdfplumber(pdf_path)
            except Exception:
                if self.debug:
                    print("[DEBUG] Falling back to PyPDF2")
        
        if PYPDF2_AVAILABLE:
            return self.extract_text_pypdf2(pdf_path)
        
        raise RuntimeError("No PDF parser available. Install pdfplumber or PyPDF2.")
    
    def extract_title(self, text: str) -> Tuple[str, str]:
        """Extract paper title - first meaningful text block before abstract."""
        # Look for text before "Abstract" header
        match = TITLE_BEFORE_ABSTRACT.search(text)
        
        if match:
            pre_abstract = text[:match.start()].strip()
            
            # Split into lines and find the first substantial block
            lines = [line.strip() for line in pre_abstract.split('\n') if line.strip()]
            
            # Filter out very short lines (likely headers/footers)
            substantial_lines = [line for line in lines if len(line) > 10]
            
            if substantial_lines:
                # Title is typically the first substantial line or first few lines
                title_candidate = substantial_lines[0]
                
                # If first line is very short, combine with next line
                if len(title_candidate) < 30 and len(substantial_lines) > 1:
                    title_candidate = substantial_lines[0] + " " + substantial_lines[1]
                
                title_block = '\n'.join(substantial_lines[:3])
                
                if self.debug:
                    print(f"[DEBUG] Title candidate: {title_candidate[:100]}")
                
                return normalize_text(title_candidate), title_block
        
        # Fallback: use first substantial line
        lines = [line.strip() for line in text.split('\n') if line.strip() and len(line.strip()) > 10]
        if lines:
            return normalize_text(lines[0]), lines[0]
        
        return "", ""
    
    def extract_authors(self, text: str, title: str) -> List[Dict[str, str]]:
        """Extract author names and emails from text between title and abstract."""
        authors = []
        
        # Find text between title and abstract
        if title:
            title_pattern = re.escape(title[:50])  # Use first 50 chars for matching
            
            title_match = re.search(title_pattern, text)
            abstract_match = TITLE_BEFORE_ABSTRACT.search(text)
            
            if title_match and abstract_match:
                author_section = text[title_match.end():abstract_match.start()].strip()
                
                # Extract emails using centralized pattern
                emails = EMAIL_PATTERN.findall(author_section)
                
                # Clean author section (remove emails, affiliations, etc.)
                clean_section = EMAIL_PATTERN.sub('', author_section)
                clean_section = re.sub(r'\d+', '', clean_section)  # Remove numbers
                clean_section = normalize_text(clean_section)
                
                # Split by common delimiters using centralized pattern
                author_names = AUTHOR_DELIMITERS.split(clean_section)
                author_names = [clean_author_name(name) for name in author_names if name.strip()]
                
                # Filter out likely non-names using utility function
                author_names = [name for name in author_names if is_valid_author_name(name)]
                
                if self.debug:
                    print(f"[DEBUG] Found {len(author_names)} author candidates")
                    print(f"[DEBUG] Found {len(emails)} emails")
                
                # Match authors with emails
                for i, name in enumerate(author_names):
                    email = emails[i] if i < len(emails) else ""
                    authors.append({"name": name, "email": email})
        
        return authors
    
    def extract_abstract(self, text: str) -> Tuple[str, str]:
        """Extract abstract text between Abstract header and next section."""
        abstract_match = ABSTRACT_HEADER.search(text)
        
        if abstract_match:
            start = abstract_match.end()
            
            # Find the next section using centralized pattern
            remaining_text = text[start:]
            next_section_match = NEXT_SECTION_HEADERS.search(remaining_text)
            
            if next_section_match:
                end = start + next_section_match.start()
                abstract_text = text[start:end]
            else:
                # Take next 1000 characters if no section found
                abstract_text = remaining_text[:1000]
            
            abstract_block = text[abstract_match.start():abstract_match.end() + len(abstract_text)]
            abstract_clean = normalize_text(abstract_text)
            
            if self.debug:
                print(f"[DEBUG] Abstract length: {len(abstract_clean)} characters")
            
            return abstract_clean, abstract_block
        
        return "", ""
    
    def extract_keywords(self, text: str) -> Tuple[List[str], str]:
        """Extract keywords from Keywords or Index Terms section."""
        match = KEYWORDS_HEADER.search(text)
        
        if match:
            keywords_block = match.group(0)
            keywords_text = match.group(2)
            
            # Split by common delimiters using centralized pattern
            keywords = KEYWORD_DELIMITERS.split(keywords_text)
            keywords = [kw.strip() for kw in keywords if kw.strip()]
            
            # Clean keywords (remove numbers, special chars)
            keywords = [re.sub(r'[^\w\s-]', '', kw) for kw in keywords]
            keywords = [kw.strip() for kw in keywords if kw.strip() and len(kw) > 2]
            
            if self.debug:
                print(f"[DEBUG] Found {len(keywords)} keywords")
            
            return keywords, keywords_block
        
        return [], ""
    
    def parse(self, pdf_path: str) -> Dict:
        """Parse PDF and extract all metadata."""
        if not Path(pdf_path).exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        # Extract raw text
        raw_text = self.extract_text(pdf_path)
        
        if not raw_text.strip():
            raise ValueError("No text could be extracted from PDF")
        
        if self.debug:
            print(f"[DEBUG] Total text length: {len(raw_text)} characters")
            print(f"[DEBUG] First 200 characters:\n{raw_text[:200]}\n")
        
        # Extract components
        title, title_block = self.extract_title(raw_text)
        authors = self.extract_authors(raw_text, title)
        abstract, abstract_block = self.extract_abstract(raw_text)
        keywords, keywords_block = self.extract_keywords(raw_text)
        
        # Build confidence notes
        confidence_notes = []
        if title:
            confidence_notes.append("Title extracted successfully")
        else:
            confidence_notes.append("Title extraction failed")
        
        if authors:
            confidence_notes.append(f"Found {len(authors)} author(s)")
        else:
            confidence_notes.append("No authors detected")
        
        if abstract:
            confidence_notes.append("Abstract extracted successfully")
        else:
            confidence_notes.append("Abstract extraction failed")
        
        if keywords:
            confidence_notes.append(f"Found {len(keywords)} keyword(s)")
        else:
            confidence_notes.append("No keywords detected")
        
        # Build result
        result = {
            "source_file": Path(pdf_path).name,
            "title": title,
            "authors": authors,
            "abstract": abstract,
            "keywords": keywords,
            "detected_sections": {
                "title_block": title_block[:200] if title_block else "",
                "abstract_block": abstract_block[:300] if abstract_block else "",
                "keywords_block": keywords_block
            },
            "extraction_metadata": {
                "parser": self.parser_used,
                "timestamp": datetime.now().astimezone().isoformat(),
                "confidence_notes": "; ".join(confidence_notes)
            }
        }
        
        return result
