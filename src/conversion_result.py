"""
ConversionResult class for representing the result of a conversion operation
"""

from .conversion_stats import ConversionStats


class ConversionResult:
    """
    Represents the result of a PDF to Markdown conversion operation
    
    Attributes:
        success (bool): Overall success status of the conversion operation
        stats (ConversionStats): Detailed statistics of the conversion
        message (str): Result message describing the outcome
    """
    
    def __init__(self, success: bool, stats: ConversionStats, message: str = ""):
        """
        Initialize conversion result
        
        Args:
            success (bool): Whether the overall operation was successful
            stats (ConversionStats): Statistics object containing conversion details
            message (str): Optional message describing the result
        """
        self.success = success
        self.stats = stats
        self.message = message
    
    def print_result(self):
        """Print the conversion result to standard output"""
        print("-" * 60)
        if self.message:
            print(self.message)
            print()
        print(self.stats.get_summary())
        print("-" * 60)
    
    def is_successful(self) -> bool:
        """
        Check if the conversion was successful
        
        Returns:
            bool: True if successful, False otherwise
        """
        return self.success
    
    def get_successful_files(self) -> list[str]:
        """
        Get list of successfully converted files
        
        Returns:
            list[str]: List of file names that were successfully converted
        """
        return self.stats.successful_files
    
    def get_failed_files(self) -> list[str]:
        """
        Get list of files that failed to convert
        
        Returns:
            list[str]: List of file names that failed to convert
        """
        return self.stats.failed_files
