"""
Unit tests for ConversionResult class
"""

from src.conversion_result import ConversionResult
from src.conversion_stats import ConversionStats


class TestConversionResult:
    """Test suite for ConversionResult class"""
    
    def test_initialization_success(self):
        """Test initialization with successful result"""
        stats = ConversionStats()
        result = ConversionResult(True, stats, "All conversions successful")
        assert result.success is True
        assert result.stats is stats
        assert result.message == "All conversions successful"
    
    def test_initialization_failure(self):
        """Test initialization with failed result"""
        stats = ConversionStats()
        result = ConversionResult(False, stats, "Some conversions failed")
        assert result.success is False
        assert result.stats is stats
        assert result.message == "Some conversions failed"
    
    def test_initialization_with_empty_message(self):
        """Test initialization with empty message"""
        stats = ConversionStats()
        result = ConversionResult(True, stats, "")
        assert result.message == ""
    
    def test_is_successful_true(self):
        """Test is_successful returns True for successful result"""
        stats = ConversionStats()
        result = ConversionResult(True, stats)
        assert result.is_successful() is True
    
    def test_is_successful_false(self):
        """Test is_successful returns False for failed result"""
        stats = ConversionStats()
        result = ConversionResult(False, stats)
        assert result.is_successful() is False
    
    def test_get_successful_files(self):
        """Test getting list of successful files"""
        stats = ConversionStats()
        stats.add_success("file1.pdf")
        stats.add_success("file2.pdf")
        result = ConversionResult(True, stats)
        
        successful = result.get_successful_files()
        assert len(successful) == 2
        assert "file1.pdf" in successful
        assert "file2.pdf" in successful
    
    def test_get_successful_files_empty(self):
        """Test getting successful files when none exist"""
        stats = ConversionStats()
        result = ConversionResult(False, stats)
        assert result.get_successful_files() == []
    
    def test_get_failed_files(self):
        """Test getting list of failed files"""
        stats = ConversionStats()
        stats.add_failure("fail1.pdf")
        stats.add_failure("fail2.pdf")
        result = ConversionResult(False, stats)
        
        failed = result.get_failed_files()
        assert len(failed) == 2
        assert "fail1.pdf" in failed
        assert "fail2.pdf" in failed
    
    def test_get_failed_files_empty(self):
        """Test getting failed files when none exist"""
        stats = ConversionStats()
        result = ConversionResult(True, stats)
        assert result.get_failed_files() == []
    
    def test_print_result_with_message(self, capsys):
        """Test printing result with message"""
        stats = ConversionStats()
        stats.set_total(2)
        stats.add_success("file1.pdf")
        result = ConversionResult(True, stats, "Conversion completed")
        
        result.print_result()
        captured = capsys.readouterr()
        
        assert "Conversion completed" in captured.out
        assert "-" * 60 in captured.out
        assert "Total files: 2" in captured.out
        assert "Successful: 1" in captured.out
    
    def test_print_result_without_message(self, capsys):
        """Test printing result without message"""
        stats = ConversionStats()
        stats.set_total(1)
        stats.add_success("file1.pdf")
        result = ConversionResult(True, stats, "")
        
        result.print_result()
        captured = capsys.readouterr()
        
        assert "-" * 60 in captured.out
        assert "Total files: 1" in captured.out
        # Empty message should not create extra blank lines issues
        assert "Successful: 1" in captured.out
    
    def test_print_result_with_failures(self, capsys):
        """Test printing result with failures"""
        stats = ConversionStats()
        stats.set_total(3)
        stats.add_success("success.pdf")
        stats.add_failure("fail1.pdf")
        stats.add_failure("fail2.pdf")
        result = ConversionResult(False, stats, "Some conversions failed")
        
        result.print_result()
        captured = capsys.readouterr()
        
        assert "Some conversions failed" in captured.out
        assert "Failed: 2" in captured.out
        assert "fail1.pdf" in captured.out
        assert "fail2.pdf" in captured.out
