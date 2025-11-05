"""
FileValidator class for validating files and paths
"""

from pathlib import Path


class FileValidator:
    """
    Utility class for file and path validation operations
    
    All methods are static as this class serves as a utility namespace
    """
    
    @staticmethod
    def validate_pdf_file(file_path: Path) -> bool:
        """
        Validate that a PDF file exists and is accessible
        
        Args:
            file_path (Path): Path to the PDF file to validate
            
        Returns:
            bool: True if the file exists and is a valid PDF file, False otherwise
        """
        if not file_path.exists():
            return False
        
        if not file_path.is_file():
            return False
        
        if file_path.suffix.lower() != '.pdf':
            return False
        
        return True
    
    @staticmethod
    def normalize_file_name(file_name: str) -> str:
        """
        Normalize a file name by adding .pdf extension if not present
        
        Args:
            file_name (str): File name to normalize
            
        Returns:
            str: Normalized file name with .pdf extension
        """
        if not file_name.lower().endswith('.pdf'):
            return f"{file_name}.pdf"
        return file_name
    
    @staticmethod
    def ensure_directory(dir_path: Path):
        """
        Ensure a directory exists, creating it if necessary
        
        Args:
            dir_path (Path): Path to the directory to ensure exists
        """
        dir_path.mkdir(parents=True, exist_ok=True)
    
    @staticmethod
    def get_markdown_path(pdf_path: Path, markdown_dir: Path) -> Path:
        """
        Generate the corresponding markdown file path for a PDF file
        
        Args:
            pdf_path (Path): Path to the PDF file
            markdown_dir (Path): Directory where markdown files are stored
            
        Returns:
            Path: Path to the corresponding markdown file
        """
        return markdown_dir / f"{pdf_path.stem}.md"
