"""
PDF to Markdown Converter Package

This package provides classes and utilities for converting PDF files to Markdown format.
"""

from .conversion_stats import ConversionStats
from .conversion_result import ConversionResult
from .file_validator import FileValidator
from .pdf_to_markdown_converter import PDFToMarkdownConverter
from .cli_handler import CLIHandler

__all__ = [
    'ConversionStats',
    'ConversionResult',
    'FileValidator',
    'PDFToMarkdownConverter',
    'CLIHandler',
]

__version__ = '1.0.0'
