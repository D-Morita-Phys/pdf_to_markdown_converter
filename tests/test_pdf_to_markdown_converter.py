"""
Unit tests for PDFToMarkdownConverter class
"""

import pytest
from pathlib import Path
from src.pdf_to_markdown_converter import PDFToMarkdownConverter


class TestPDFToMarkdownConverter:
    """Test suite for PDFToMarkdownConverter class"""
    
    def test_initialization(self, tmp_path):
        """Test converter initialization"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        
        assert converter.pdf_dir == pdf_dir
        assert converter.markdown_dir == markdown_dir
        assert converter.converter is not None
        assert converter.conversion_stats is not None
    
    def test_initialization_creates_markdown_dir(self, tmp_path):
        """Test that markdown directory is created if it doesn't exist"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        assert not markdown_dir.exists()
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        assert markdown_dir.exists()
    
    def test_get_pdf_files_empty(self, tmp_path):
        """Test getting PDF files from empty directory"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        pdf_files = converter._get_pdf_files()
        
        assert pdf_files == []
    
    def test_get_pdf_files_multiple(self, tmp_path):
        """Test getting multiple PDF files"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        # Create PDF files
        (pdf_dir / "file1.pdf").write_bytes(b"%PDF")
        (pdf_dir / "file2.pdf").write_bytes(b"%PDF")
        (pdf_dir / "file3.pdf").write_bytes(b"%PDF")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        pdf_files = converter._get_pdf_files()
        
        assert len(pdf_files) == 3
        assert all(f.suffix == ".pdf" for f in pdf_files)
    
    def test_get_pdf_files_sorted(self, tmp_path):
        """Test that PDF files are returned sorted"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        # Create files in non-alphabetical order
        (pdf_dir / "c_file.pdf").write_bytes(b"%PDF")
        (pdf_dir / "a_file.pdf").write_bytes(b"%PDF")
        (pdf_dir / "b_file.pdf").write_bytes(b"%PDF")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        pdf_files = converter._get_pdf_files()
        
        names = [f.name for f in pdf_files]
        assert names == ["a_file.pdf", "b_file.pdf", "c_file.pdf"]
    
    def test_get_pdf_files_ignores_non_pdf(self, tmp_path):
        """Test that non-PDF files are ignored"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        (pdf_dir / "document.pdf").write_bytes(b"%PDF")
        (pdf_dir / "readme.txt").write_text("Not a PDF")
        (pdf_dir / "image.jpg").write_bytes(b"JPG data")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        pdf_files = converter._get_pdf_files()
        
        assert len(pdf_files) == 1
        assert pdf_files[0].name == "document.pdf"
    
    def test_get_converted_files_empty(self, tmp_path):
        """Test getting converted files when none exist"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        # Don't create markdown_dir
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        converted = converter._get_converted_files()
        
        assert converted == set()
    
    def test_get_converted_files_multiple(self, tmp_path):
        """Test getting multiple converted files"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        markdown_dir.mkdir()
        
        # Create markdown files
        (markdown_dir / "file1.md").write_text("# File 1")
        (markdown_dir / "file2.md").write_text("# File 2")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        converted = converter._get_converted_files()
        
        assert len(converted) == 2
        assert "file1" in converted
        assert "file2" in converted
    
    def test_convert_single_file_success(self, tmp_path, mock_markitdown):
        """Test successful conversion of single file"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        pdf_file = pdf_dir / "test.pdf"
        pdf_file.write_bytes(b"%PDF-1.4\n")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        result = converter._convert_single_file(pdf_file)
        
        assert result is True
        assert (markdown_dir / "test.md").exists()
        assert "test.pdf" in converter.conversion_stats.successful_files
    
    def test_convert_single_file_failure(self, tmp_path, mocker):
        """Test failed conversion of single file"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        pdf_file = pdf_dir / "test.pdf"
        pdf_file.write_bytes(b"%PDF-1.4\n")
        
        # Mock MarkItDown to raise exception
        mock_converter = mocker.MagicMock()
        mock_converter.convert.side_effect = Exception("Conversion error")
        mocker.patch('src.pdf_to_markdown_converter.MarkItDown', return_value=mock_converter)
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        result = converter._convert_single_file(pdf_file)
        
        assert result is False
        assert "test.pdf" in converter.conversion_stats.failed_files
    
    def test_convert_all_unconverted_no_files(self, tmp_path, mock_markitdown, capsys):
        """Test converting when no PDF files exist"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        result = converter.convert_all_unconverted()
        
        captured = capsys.readouterr()
        assert "No PDF files need to be converted" in captured.out
        assert result.is_successful() is True
    
    def test_convert_all_unconverted_all_converted(self, tmp_path, mock_markitdown, capsys):
        """Test when all PDFs are already converted"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        markdown_dir.mkdir()
        
        # Create PDF and corresponding markdown
        (pdf_dir / "test.pdf").write_bytes(b"%PDF")
        (markdown_dir / "test.md").write_text("# Test")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        result = converter.convert_all_unconverted()
        
        captured = capsys.readouterr()
        assert "No PDF files need to be converted" in captured.out
    
    def test_convert_all_unconverted_some_new(self, tmp_path, mock_markitdown):
        """Test converting with some unconverted PDFs"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        markdown_dir.mkdir()
        
        # Create PDFs
        (pdf_dir / "converted.pdf").write_bytes(b"%PDF")
        (pdf_dir / "new1.pdf").write_bytes(b"%PDF")
        (pdf_dir / "new2.pdf").write_bytes(b"%PDF")
        
        # Create markdown for one
        (markdown_dir / "converted.md").write_text("# Converted")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        result = converter.convert_all_unconverted()
        
        assert len(result.get_successful_files()) == 2
        assert "new1.pdf" in result.get_successful_files()
        assert "new2.pdf" in result.get_successful_files()
    
    def test_convert_specific_files_success(self, tmp_path, mock_markitdown):
        """Test converting specific files successfully"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        (pdf_dir / "file1.pdf").write_bytes(b"%PDF")
        (pdf_dir / "file2.pdf").write_bytes(b"%PDF")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        result = converter.convert_specific_files(["file1.pdf", "file2.pdf"])
        
        assert len(result.get_successful_files()) == 2
        assert (markdown_dir / "file1.md").exists()
        assert (markdown_dir / "file2.md").exists()
    
    def test_convert_specific_files_not_found(self, tmp_path, mock_markitdown):
        """Test converting specific files that don't exist"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        result = converter.convert_specific_files(["nonexistent.pdf"])
        
        assert len(result.get_successful_files()) == 0
        assert len(result.get_failed_files()) == 1
        assert "nonexistent.pdf" in result.get_failed_files()
    
    def test_convert_specific_files_without_extension(self, tmp_path, mock_markitdown):
        """Test converting files specified without extension"""
        pdf_dir = tmp_path / "pdf"
        markdown_dir = tmp_path / "markdown"
        pdf_dir.mkdir()
        
        (pdf_dir / "document.pdf").write_bytes(b"%PDF")
        
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        result = converter.convert_specific_files(["document"])
        
        assert len(result.get_successful_files()) == 1
        assert (markdown_dir / "document.md").exists()
