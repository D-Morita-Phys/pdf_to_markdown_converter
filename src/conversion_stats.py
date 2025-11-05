"""
ConversionStats class for tracking PDF to Markdown conversion statistics
"""


class ConversionStats:
    """
    Manages statistics for PDF to Markdown conversion operations
    
    Attributes:
        total_files (int): Total number of files to be processed
        successful_files (list[str]): List of successfully converted file names
        failed_files (list[str]): List of file names that failed to convert
    """
    
    def __init__(self):
        """Initialize conversion statistics"""
        self.total_files: int = 0
        self.successful_files: list[str] = []
        self.failed_files: list[str] = []
    
    def set_total(self, count: int):
        """
        Set the total number of files to process
        
        Args:
            count (int): Total number of files
        """
        self.total_files = count
    
    def add_success(self, file_name: str):
        """
        Record a successful conversion
        
        Args:
            file_name (str): Name of the successfully converted file
        """
        self.successful_files.append(file_name)
    
    def add_failure(self, file_name: str):
        """
        Record a failed conversion
        
        Args:
            file_name (str): Name of the file that failed to convert
        """
        self.failed_files.append(file_name)
    
    def get_success_count(self) -> int:
        """
        Get the number of successful conversions
        
        Returns:
            int: Number of successfully converted files
        """
        return len(self.successful_files)
    
    def get_failure_count(self) -> int:
        """
        Get the number of failed conversions
        
        Returns:
            int: Number of files that failed to convert
        """
        return len(self.failed_files)
    
    def get_summary(self) -> str:
        """
        Generate a summary string of conversion statistics
        
        Returns:
            str: Formatted summary of conversion results
        """
        summary_lines = [
            f"Total files: {self.total_files}",
            f"Successful: {self.get_success_count()}",
            f"Failed: {self.get_failure_count()}"
        ]
        
        if self.successful_files:
            summary_lines.append("\nSuccessfully converted:")
            for file_name in self.successful_files:
                summary_lines.append(f"  ✓ {file_name}")
        
        if self.failed_files:
            summary_lines.append("\nFailed to convert:")
            for file_name in self.failed_files:
                summary_lines.append(f"  ✗ {file_name}")
        
        return "\n".join(summary_lines)
    
    def reset(self):
        """Reset all statistics to initial state"""
        self.total_files = 0
        self.successful_files = []
        self.failed_files = []
