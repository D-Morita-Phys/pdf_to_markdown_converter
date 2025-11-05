"""
Pytest configuration and shared fixtures for PDF to Markdown converter tests
"""

import pytest
from unittest.mock import MagicMock


@pytest.fixture
def sample_pdf(tmp_path):
    """
    Create a sample PDF file for testing
    
    Args:
        tmp_path: pytest temporary directory fixture
        
    Returns:
        Path: Path to the created sample PDF file
    """
    pdf_file = tmp_path / "test_document.pdf"
    pdf_file.write_bytes(b"%PDF-1.4\n%Sample PDF content")
    return pdf_file


@pytest.fixture
def sample_pdfs(tmp_path):
    """
    Create multiple sample PDF files for testing
    
    Args:
        tmp_path: pytest temporary directory fixture
        
    Returns:
        list[Path]: List of paths to created PDF files
    """
    pdf_files = []
    for i in range(3):
        pdf_file = tmp_path / f"document_{i+1}.pdf"
        pdf_file.write_bytes(b"%PDF-1.4\n%Sample PDF content")
        pdf_files.append(pdf_file)
    return pdf_files


@pytest.fixture
def sample_markdown(tmp_path):
    """
    Create a sample Markdown file for testing
    
    Args:
        tmp_path: pytest temporary directory fixture
        
    Returns:
        Path: Path to the created sample Markdown file
    """
    md_file = tmp_path / "test_document.md"
    md_file.write_text("# Test Document\n\nThis is a test.")
    return md_file


@pytest.fixture
def mock_markitdown(mocker):
    """
    Mock MarkItDown converter for testing without actual PDF conversion
    
    Args:
        mocker: pytest-mock fixture
        
    Returns:
        MagicMock: Mocked MarkItDown instance
    """
    mock = MagicMock()
    mock_result = MagicMock()
    mock_result.text_content = "# Converted Content\n\nThis is converted text."
    mock.convert.return_value = mock_result
    
    # Patch the MarkItDown import
    mocker.patch('src.pdf_to_markdown_converter.MarkItDown', return_value=mock)
    return mock


@pytest.fixture
def pdf_dir(tmp_path):
    """
    Create a temporary PDF directory
    
    Args:
        tmp_path: pytest temporary directory fixture
        
    Returns:
        Path: Path to the PDF directory
    """
    pdf_directory = tmp_path / "pdf"
    pdf_directory.mkdir()
    return pdf_directory


@pytest.fixture
def markdown_dir(tmp_path):
    """
    Create a temporary Markdown directory
    
    Args:
        tmp_path: pytest temporary directory fixture
        
    Returns:
        Path: Path to the Markdown directory
    """
    md_directory = tmp_path / "markdown"
    md_directory.mkdir()
    return md_directory


@pytest.fixture
def converter_with_temp_dirs(tmp_path):
    """
    Create a PDFToMarkdownConverter with temporary directories
    
    Args:
        tmp_path: pytest temporary directory fixture
        mock_markitdown: Mocked MarkItDown instance
        
    Returns:
        PDFToMarkdownConverter: Converter instance for testing
    """
    from src.pdf_to_markdown_converter import PDFToMarkdownConverter
    
    pdf_directory = tmp_path / "pdf"
    md_directory = tmp_path / "markdown"
    pdf_directory.mkdir()
    
    return PDFToMarkdownConverter(pdf_directory, md_directory)
