"""
Utility functions for text processing and normalization.
"""

import re
from typing import List
from .regex_patterns import HYPHENATION_PATTERN, WHITESPACE_PATTERN


def fix_hyphenation(text: str) -> str:
    """
    Fix hyphenation across line breaks.
    
    Converts patterns like:
        "hy-\nphen" -> "hyphen"
        "com-\nputer" -> "computer"
    
    Args:
        text: Input text with potential hyphenation issues
        
    Returns:
        Text with hyphenation fixed
    """
    return HYPHENATION_PATTERN.sub(r'\1\2', text)


def normalize_whitespace(text: str) -> str:
    """
    Normalize all whitespace to single spaces.
    
    Converts multiple spaces, tabs, newlines to single space.
    Also strips leading/trailing whitespace.
    
    Args:
        text: Input text with irregular whitespace
        
    Returns:
        Text with normalized whitespace
    """
    text = WHITESPACE_PATTERN.sub(' ', text)
    return text.strip()


def normalize_text(text: str) -> str:
    """
    Apply all text normalization steps.
    
    Combines hyphenation fixing and whitespace normalization.
    
    Args:
        text: Raw input text
        
    Returns:
        Fully normalized text
    """
    text = fix_hyphenation(text)
    text = normalize_whitespace(text)
    return text


def slugify(text: str, max_length: int = 50) -> str:
    """
    Convert text to a slug (lowercase, hyphenated).
    
    Useful for creating filenames from titles.
    
    Args:
        text: Input text
        max_length: Maximum length of slug
        
    Returns:
        Slugified text
    """
    # Convert to lowercase
    text = text.lower()
    
    # Replace spaces and special chars with hyphens
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', '-', text)
    
    # Trim to max length
    text = text[:max_length].strip('-')
    
    return text


def clean_author_name(name: str) -> str:
    """
    Clean and normalize author name.
    
    Removes extra whitespace, numbers, and special characters.
    
    Args:
        name: Raw author name
        
    Returns:
        Cleaned author name
    """
    # Remove numbers (affiliation markers)
    name = re.sub(r'\d+', '', name)
    
    # Remove special characters except spaces, hyphens, apostrophes
    name = re.sub(r'[^\w\s\-\']', '', name)
    
    # Normalize whitespace
    name = normalize_whitespace(name)
    
    return name


def is_valid_author_name(name: str) -> bool:
    """
    Check if a string is likely a valid author name.
    
    Filters out institutional names, emails, and other noise.
    
    Args:
        name: Candidate author name
        
    Returns:
        True if likely a valid name, False otherwise
    """
    # Length check
    if len(name) < 5 or len(name) > 50:
        return False
    
    # Must contain at least one space (first + last name)
    if ' ' not in name:
        return False
    
    # Should not contain institutional keywords
    institutional_keywords = ['university', 'department', 'institute', 'college', 'laboratory', 'lab']
    if any(keyword in name.lower() for keyword in institutional_keywords):
        return False
    
    # Should not contain email-like patterns
    if '@' in name or '.com' in name or '.edu' in name:
        return False
    
    return True


def split_into_sentences(text: str) -> List[str]:
    """
    Split text into sentences.
    
    Simple sentence splitter for abstracts.
    
    Args:
        text: Input text
        
    Returns:
        List of sentences
    """
    # Split on period, exclamation, question mark followed by space
    sentences = re.split(r'[.!?]\s+', text)
    return [s.strip() for s in sentences if s.strip()]


def truncate_text(text: str, max_length: int = 200, suffix: str = "...") -> str:
    """
    Truncate text to maximum length.
    
    Args:
        text: Input text
        max_length: Maximum length
        suffix: Suffix to add if truncated
        
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)].strip() + suffix


def extract_first_n_words(text: str, n: int = 50) -> str:
    """
    Extract first N words from text.
    
    Args:
        text: Input text
        n: Number of words to extract
        
    Returns:
        First N words
    """
    words = text.split()
    return ' '.join(words[:n])
