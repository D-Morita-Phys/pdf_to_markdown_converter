"""
PDFToMarkdownConverter class for managing PDF to Markdown conversion operations
"""

from pathlib import Path
from markitdown import MarkItDown

from .conversion_stats import ConversionStats
from .conversion_result import ConversionResult
from .file_validator import FileValidator


class PDFToMarkdownConverter:
    """
    Main class for managing PDF to Markdown conversion operations
    
    Attributes:
        pdf_dir (Path): Directory containing PDF files
        markdown_dir (Path): Directory for output markdown files
        converter (MarkItDown): MarkItDown converter instance
        conversion_stats (ConversionStats): Statistics tracker for conversions
    """
    
    def __init__(self, pdf_dir: Path, markdown_dir: Path):
        """
        Initialize the PDF to Markdown converter
        
        Args:
            pdf_dir (Path): Directory containing PDF files to convert
            markdown_dir (Path): Directory where markdown files will be saved
        """
        self.pdf_dir = Path(pdf_dir)
        self.markdown_dir = Path(markdown_dir)
        self.converter = MarkItDown()
        self.conversion_stats = ConversionStats()
        
        # Ensure directories exist
        FileValidator.ensure_directory(self.markdown_dir)
    
    def convert_all_unconverted(self) -> ConversionResult:
        """
        Convert all PDF files that haven't been converted yet
        
        Returns:
            ConversionResult: Result object containing conversion statistics
        """
        pdf_files = self._get_pdf_files()
        converted_files = self._get_converted_files()
        
        # Identify unconverted PDF files
        unconverted = [f for f in pdf_files if f.stem not in converted_files]
        
        if not unconverted:
            message = "No PDF files need to be converted."
            print(message)
            return ConversionResult(True, self.conversion_stats, message)
        
        print(f"\nUnconverted PDF files: {len(unconverted)} files")
        print("-" * 60)
        
        # Reset stats and set total
        self.conversion_stats.reset()
        self.conversion_stats.set_total(len(unconverted))
        
        # Convert each file
        for pdf_file in unconverted:
            self._convert_single_file(pdf_file)
            print()
        
        # Generate result
        success = self.conversion_stats.get_failure_count() == 0
        message = f"Conversion completed: {self.conversion_stats.get_success_count()}/{len(unconverted)} files successfully converted."
        
        result = ConversionResult(success, self.conversion_stats, message)
        result.print_result()
        
        return result
    
    def convert_specific_files(self, file_names: list[str]) -> ConversionResult:
        """
        Convert specified PDF files
        
        Args:
            file_names (list[str]): List of PDF file names to convert
            
        Returns:
            ConversionResult: Result object containing conversion statistics
        """
        print(f"\nSpecified PDF files: {len(file_names)} files")
        print("-" * 60)
        
        # Reset stats and set total
        self.conversion_stats.reset()
        self.conversion_stats.set_total(len(file_names))
        
        # Convert each specified file
        for file_name in file_names:
            normalized_name = FileValidator.normalize_file_name(file_name)
            pdf_path = self.pdf_dir / normalized_name
            
            if not pdf_path.exists():
                print(f"✗ Error: {file_name} not found")
                self.conversion_stats.add_failure(file_name)
                print()
                continue
            
            self._convert_single_file(pdf_path)
            print()
        
        # Generate result
        success = self.conversion_stats.get_failure_count() == 0
        message = f"Conversion completed: {self.conversion_stats.get_success_count()}/{len(file_names)} files successfully converted."
        
        result = ConversionResult(success, self.conversion_stats, message)
        result.print_result()
        
        return result
    
    def _get_pdf_files(self) -> list[Path]:
        """
        Get all PDF files in the PDF directory
        
        Returns:
            list[Path]: Sorted list of PDF file paths
        """
        return sorted([f for f in self.pdf_dir.glob("*.pdf") if f.is_file()])
    
    def _get_converted_files(self) -> set[str]:
        """
        Get the set of already converted markdown file names
        
        Returns:
            set[str]: Set of file stems (names without extension) that have been converted
        """
        if not self.markdown_dir.exists():
            return set()
        return {f.stem for f in self.markdown_dir.glob("*.md") if f.is_file()}
    
    def _convert_single_file(self, pdf_path: Path) -> bool:
        """
        Convert a single PDF file to Markdown
        
        Args:
            pdf_path (Path): Path to the PDF file to convert
            
        Returns:
            bool: True if conversion was successful, False otherwise
        """
        markdown_path = FileValidator.get_markdown_path(pdf_path, self.markdown_dir)
        
        print(f"Converting: {pdf_path.name} -> {markdown_path.name}")
        
        try:
            # Convert PDF to Markdown
            result = self.converter.convert(str(pdf_path))
            
            # Save as Markdown file
            FileValidator.ensure_directory(markdown_path.parent)
            with open(markdown_path, 'w', encoding='utf-8') as f:
                f.write(result.text_content)
            
            print(f"✓ Completed: {markdown_path.name}")
            self.conversion_stats.add_success(pdf_path.name)
            return True
        
        except Exception as e:
            print(f"✗ Error: Failed to convert {pdf_path.name}")
            print(f"  Reason: {e}")
            self.conversion_stats.add_failure(pdf_path.name)
            return False
