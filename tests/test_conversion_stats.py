"""
Unit tests for ConversionStats class
"""

from src.conversion_stats import ConversionStats


class TestConversionStats:
    """Test suite for ConversionStats class"""
    
    def test_initialization(self):
        """Test that ConversionStats initializes correctly"""
        stats = ConversionStats()
        assert stats.total_files == 0
        assert stats.successful_files == []
        assert stats.failed_files == []
    
    def test_set_total(self):
        """Test setting total number of files"""
        stats = ConversionStats()
        stats.set_total(5)
        assert stats.total_files == 5
    
    def test_add_success_single(self):
        """Test adding a single successful conversion"""
        stats = ConversionStats()
        stats.add_success("file1.pdf")
        assert len(stats.successful_files) == 1
        assert "file1.pdf" in stats.successful_files
    
    def test_add_success_multiple(self):
        """Test adding multiple successful conversions"""
        stats = ConversionStats()
        stats.add_success("file1.pdf")
        stats.add_success("file2.pdf")
        stats.add_success("file3.pdf")
        assert len(stats.successful_files) == 3
        assert stats.successful_files == ["file1.pdf", "file2.pdf", "file3.pdf"]
    
    def test_add_failure_single(self):
        """Test adding a single failed conversion"""
        stats = ConversionStats()
        stats.add_failure("failed.pdf")
        assert len(stats.failed_files) == 1
        assert "failed.pdf" in stats.failed_files
    
    def test_add_failure_multiple(self):
        """Test adding multiple failed conversions"""
        stats = ConversionStats()
        stats.add_failure("fail1.pdf")
        stats.add_failure("fail2.pdf")
        assert len(stats.failed_files) == 2
        assert stats.failed_files == ["fail1.pdf", "fail2.pdf"]
    
    def test_get_success_count(self):
        """Test getting success count"""
        stats = ConversionStats()
        assert stats.get_success_count() == 0
        stats.add_success("file1.pdf")
        assert stats.get_success_count() == 1
        stats.add_success("file2.pdf")
        assert stats.get_success_count() == 2
    
    def test_get_failure_count(self):
        """Test getting failure count"""
        stats = ConversionStats()
        assert stats.get_failure_count() == 0
        stats.add_failure("fail1.pdf")
        assert stats.get_failure_count() == 1
        stats.add_failure("fail2.pdf")
        assert stats.get_failure_count() == 2
    
    def test_get_summary_empty(self):
        """Test summary when no conversions have been recorded"""
        stats = ConversionStats()
        summary = stats.get_summary()
        assert "Total files: 0" in summary
        assert "Successful: 0" in summary
        assert "Failed: 0" in summary
    
    def test_get_summary_with_successes(self):
        """Test summary with successful conversions"""
        stats = ConversionStats()
        stats.set_total(2)
        stats.add_success("file1.pdf")
        stats.add_success("file2.pdf")
        summary = stats.get_summary()
        assert "Total files: 2" in summary
        assert "Successful: 2" in summary
        assert "Successfully converted:" in summary
        assert "✓ file1.pdf" in summary
        assert "✓ file2.pdf" in summary
    
    def test_get_summary_with_failures(self):
        """Test summary with failed conversions"""
        stats = ConversionStats()
        stats.set_total(2)
        stats.add_failure("fail1.pdf")
        stats.add_failure("fail2.pdf")
        summary = stats.get_summary()
        assert "Total files: 2" in summary
        assert "Failed: 2" in summary
        assert "Failed to convert:" in summary
        assert "✗ fail1.pdf" in summary
        assert "✗ fail2.pdf" in summary
    
    def test_get_summary_mixed(self):
        """Test summary with both successes and failures"""
        stats = ConversionStats()
        stats.set_total(4)
        stats.add_success("success1.pdf")
        stats.add_success("success2.pdf")
        stats.add_failure("fail1.pdf")
        stats.add_failure("fail2.pdf")
        summary = stats.get_summary()
        assert "Total files: 4" in summary
        assert "Successful: 2" in summary
        assert "Failed: 2" in summary
        assert "success1.pdf" in summary
        assert "fail1.pdf" in summary
    
    def test_reset(self):
        """Test resetting statistics"""
        stats = ConversionStats()
        stats.set_total(5)
        stats.add_success("file1.pdf")
        stats.add_success("file2.pdf")
        stats.add_failure("fail1.pdf")
        
        stats.reset()
        
        assert stats.total_files == 0
        assert stats.successful_files == []
        assert stats.failed_files == []
        assert stats.get_success_count() == 0
        assert stats.get_failure_count() == 0
