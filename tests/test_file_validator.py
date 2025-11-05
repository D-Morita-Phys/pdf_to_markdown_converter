"""
Unit tests for FileValidator class
"""

from pathlib import Path
from src.file_validator import FileValidator


class TestFileValidator:
    """Test suite for FileValidator class"""
    
    # PDFファイル検証テスト
    def test_validate_pdf_file_exists(self, tmp_path):
        """Test validation of existing PDF file"""
        pdf_file = tmp_path / "test.pdf"
        pdf_file.write_bytes(b"%PDF-1.4\n")
        
        assert FileValidator.validate_pdf_file(pdf_file) is True
    
    def test_validate_pdf_file_not_exists(self, tmp_path):
        """Test validation of non-existent file"""
        pdf_file = tmp_path / "nonexistent.pdf"
        assert FileValidator.validate_pdf_file(pdf_file) is False
    
    def test_validate_pdf_file_wrong_extension(self, tmp_path):
        """Test validation of file with wrong extension"""
        txt_file = tmp_path / "test.txt"
        txt_file.write_text("Not a PDF")
        assert FileValidator.validate_pdf_file(txt_file) is False
    
    def test_validate_pdf_file_is_directory(self, tmp_path):
        """Test validation when path is a directory"""
        pdf_dir = tmp_path / "test.pdf"
        pdf_dir.mkdir()
        assert FileValidator.validate_pdf_file(pdf_dir) is False
    
    def test_validate_pdf_file_case_insensitive_extension(self, tmp_path):
        """Test validation with uppercase extension"""
        pdf_file = tmp_path / "test.PDF"
        pdf_file.write_bytes(b"%PDF-1.4\n")
        assert FileValidator.validate_pdf_file(pdf_file) is True
    
    # ファイル名正規化テスト
    def test_normalize_file_name_without_extension(self):
        """Test normalizing file name without extension"""
        result = FileValidator.normalize_file_name("document")
        assert result == "document.pdf"
    
    def test_normalize_file_name_with_extension(self):
        """Test normalizing file name with .pdf extension"""
        result = FileValidator.normalize_file_name("document.pdf")
        assert result == "document.pdf"
    
    def test_normalize_file_name_with_uppercase_extension(self):
        """Test normalizing file name with uppercase extension"""
        result = FileValidator.normalize_file_name("document.PDF")
        assert result == "document.PDF"
    
    def test_normalize_file_name_with_mixed_case_extension(self):
        """Test normalizing file name with mixed case extension"""
        result = FileValidator.normalize_file_name("document.Pdf")
        assert result == "document.Pdf"
    
    def test_normalize_file_name_empty_string(self):
        """Test normalizing empty string"""
        result = FileValidator.normalize_file_name("")
        assert result == ".pdf"
    
    # ディレクトリ確保テスト
    def test_ensure_directory_creates_new(self, tmp_path):
        """Test creating a new directory"""
        new_dir = tmp_path / "new_directory"
        assert not new_dir.exists()
        
        FileValidator.ensure_directory(new_dir)
        assert new_dir.exists()
        assert new_dir.is_dir()
    
    def test_ensure_directory_exists_already(self, tmp_path):
        """Test with existing directory"""
        existing_dir = tmp_path / "existing"
        existing_dir.mkdir()
        
        # Should not raise error
        FileValidator.ensure_directory(existing_dir)
        assert existing_dir.exists()
    
    def test_ensure_directory_nested(self, tmp_path):
        """Test creating nested directories"""
        nested_dir = tmp_path / "level1" / "level2" / "level3"
        assert not nested_dir.exists()
        
        FileValidator.ensure_directory(nested_dir)
        assert nested_dir.exists()
        assert nested_dir.is_dir()
    
    # Markdownパス生成テスト
    def test_get_markdown_path(self, tmp_path):
        """Test generating markdown path from PDF path"""
        pdf_path = tmp_path / "document.pdf"
        markdown_dir = tmp_path / "markdown"
        
        result = FileValidator.get_markdown_path(pdf_path, markdown_dir)
        
        assert result == markdown_dir / "document.md"
        assert result.suffix == ".md"
    
    def test_get_markdown_path_stem_preservation(self, tmp_path):
        """Test that file stem is preserved"""
        pdf_path = tmp_path / "my_document_v2.pdf"
        markdown_dir = tmp_path / "output"
        
        result = FileValidator.get_markdown_path(pdf_path, markdown_dir)
        
        assert result.stem == "my_document_v2"
        assert result.name == "my_document_v2.md"
    
    def test_get_markdown_path_with_special_characters(self, tmp_path):
        """Test with special characters in filename"""
        pdf_path = tmp_path / "test-file_123.pdf"
        markdown_dir = tmp_path / "markdown"
        
        result = FileValidator.get_markdown_path(pdf_path, markdown_dir)
        
        assert result.stem == "test-file_123"
        assert result.name == "test-file_123.md"
