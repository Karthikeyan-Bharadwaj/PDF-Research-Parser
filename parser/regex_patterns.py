"""
Central regex patterns for PDF research paper parsing.
All patterns are compiled for better performance.
"""

import re

# Title Detection
# Matches the first substantial text block before the abstract
TITLE_BEFORE_ABSTRACT = re.compile(r'(?i)\babstract\b')

# Author Detection
# Email pattern - matches standard email addresses
EMAIL_PATTERN = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')

# Author name delimiters - split by comma, "and", or newline
AUTHOR_DELIMITERS = re.compile(r',|\band\b|\n')

# Filter out institutional affiliations (not author names)
AFFILIATION_KEYWORDS = re.compile(r'university|department|institute|college|school|laboratory|lab\b', re.IGNORECASE)

# Abstract Detection
# Matches "Abstract" header with optional colon or dash
ABSTRACT_HEADER = re.compile(r'(?i)\babstract\b\s*[:\-]?\s*')

# Common section headers that typically follow the abstract
NEXT_SECTION_HEADERS = re.compile(
    r'(?i)\b(introduction|background|methods?|methodology|results?|keywords?|index terms|'
    r'related work|literature review|motivation|contributions?)\b'
)

# Keywords Detection
# Matches "Keywords:" or "Index Terms:" followed by the keyword list
KEYWORDS_HEADER = re.compile(
    r'(?i)(keywords?|index terms?|key words?)\s*[:\-]\s*([^\n]+(?:\n(?![A-Z][a-z]+:)[^\n]+)*)'
)

# Keyword delimiters - split by comma, semicolon, bullet points, or "and"
KEYWORD_DELIMITERS = re.compile(r'[,;·•]|\band\b')

# Text Normalization
# Hyphenation across line breaks - matches word-\nword pattern
HYPHENATION_PATTERN = re.compile(r'(\w+)-\s*\n\s*(\w+)')

# Multiple whitespace - normalize to single space
WHITESPACE_PATTERN = re.compile(r'\s+')

# Remove numbers (used for cleaning author sections from affiliation numbers)
NUMBERS_PATTERN = re.compile(r'\d+')

# Special characters cleanup for keywords
SPECIAL_CHARS_PATTERN = re.compile(r'[^\w\s-]')

# Section Detection Helpers
# Matches lines that are likely section headers (short, capitalized)
SECTION_HEADER_PATTERN = re.compile(r'^[A-Z][A-Za-z\s]{2,30}$', re.MULTILINE)

# Matches DOI patterns (optional - for future enhancement)
DOI_PATTERN = re.compile(r'\b(10\.\d{4,}(?:\.\d+)*\/(?:(?!["&\'<>])\S)+)\b')

# Matches URLs (optional - for future enhancement)
URL_PATTERN = re.compile(r'https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&/=]*)')

# Common noise patterns to filter out
# Matches page numbers, headers, footers
PAGE_NUMBER_PATTERN = re.compile(r'^\s*\d+\s*$')
HEADER_FOOTER_PATTERN = re.compile(r'^(?:page|proceedings|conference|journal|volume|issue)\s+\d+', re.IGNORECASE)
