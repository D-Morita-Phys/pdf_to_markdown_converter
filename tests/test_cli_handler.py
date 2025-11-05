"""
Unit tests for CLIHandler class
"""

import pytest
import sys
from unittest.mock import MagicMock
from src.cli_handler import CLIHandler


class TestCLIHandler:
    """Test suite for CLIHandler class"""
    
    def test_initialization(self):
        """Test CLIHandler initialization"""
        cli = CLIHandler()
        assert cli.parser is not None
        assert cli.args is None
    
    def test_create_parser_has_all_option(self):
        """Test that parser has --all option"""
        cli = CLIHandler()
        
        # Test by parsing with -a
        sys.argv = ['test', '-a']
        args = cli.parser.parse_args()
        assert hasattr(args, 'all')
        assert args.all is True
    
    def test_create_parser_has_target_option(self):
        """Test that parser has --target option"""
        cli = CLIHandler()
        
        sys.argv = ['test', '-t', 'file1.pdf']
        args = cli.parser.parse_args()
        assert hasattr(args, 'target')
        assert args.target == ['file1.pdf']
    
    def test_create_parser_has_help_option(self):
        """Test that parser has --help option"""
        cli = CLIHandler()
        
        sys.argv = ['test', '-h']
        args = cli.parser.parse_args()
        assert hasattr(args, 'help')
        assert args.help is True
    
    def test_parse_args_all_option(self, monkeypatch):
        """Test parsing -a option"""
        monkeypatch.setattr(sys, 'argv', ['test', '-a'])
        cli = CLIHandler()
        args = cli.parse_args()
        
        assert args.all is True
        assert args.target is None
        assert args.help is False
    
    def test_parse_args_target_option(self, monkeypatch):
        """Test parsing -t option"""
        monkeypatch.setattr(sys, 'argv', ['test', '-t', 'file1.pdf'])
        cli = CLIHandler()
        args = cli.parse_args()
        
        assert args.all is False
        assert args.target == ['file1.pdf']
        assert args.help is False
    
    def test_parse_args_help_option(self, monkeypatch):
        """Test parsing -h option"""
        monkeypatch.setattr(sys, 'argv', ['test', '-h'])
        cli = CLIHandler()
        args = cli.parse_args()
        
        assert args.all is False
        assert args.target is None
        assert args.help is True
    
    def test_parse_args_multiple_targets(self, monkeypatch):
        """Test parsing multiple target files"""
        monkeypatch.setattr(sys, 'argv', ['test', '-t', 'file1.pdf', 'file2.pdf', 'file3.pdf'])
        cli = CLIHandler()
        args = cli.parse_args()
        
        assert args.target == ['file1.pdf', 'file2.pdf', 'file3.pdf']
        assert len(args.target) == 3
    
    def test_parse_args_long_options(self, monkeypatch):
        """Test parsing with long option names"""
        monkeypatch.setattr(sys, 'argv', ['test', '--all'])
        cli = CLIHandler()
        args = cli.parse_args()
        
        assert args.all is True
    
    def test_show_usage(self, capsys):
        """Test showing usage instructions"""
        cli = CLIHandler()
        cli.show_usage()
        
        captured = capsys.readouterr()
        assert "PDF to Markdown Conversion Script" in captured.out
        assert "Usage:" in captured.out
        assert "-a, --all" in captured.out
        assert "-t, --target" in captured.out
        assert "-h, --help" in captured.out
        assert "Examples:" in captured.out
    
    def test_execute_no_args(self, monkeypatch, capsys):
        """Test execute with no arguments"""
        monkeypatch.setattr(sys, 'argv', ['test'])
        cli = CLIHandler()
        converter = MagicMock()
        
        cli.execute(converter)
        
        captured = capsys.readouterr()
        assert "Usage:" in captured.out
        converter.convert_all_unconverted.assert_not_called()
        converter.convert_specific_files.assert_not_called()
    
    def test_execute_help(self, monkeypatch, capsys):
        """Test execute with -h option"""
        monkeypatch.setattr(sys, 'argv', ['test', '-h'])
        cli = CLIHandler()
        converter = MagicMock()
        
        cli.execute(converter)
        
        captured = capsys.readouterr()
        assert "Usage:" in captured.out
        converter.convert_all_unconverted.assert_not_called()
        converter.convert_specific_files.assert_not_called()
    
    def test_execute_all(self, monkeypatch):
        """Test execute with -a option"""
        monkeypatch.setattr(sys, 'argv', ['test', '-a'])
        cli = CLIHandler()
        converter = MagicMock()
        
        cli.execute(converter)
        
        converter.convert_all_unconverted.assert_called_once()
        converter.convert_specific_files.assert_not_called()
    
    def test_execute_target(self, monkeypatch):
        """Test execute with -t option"""
        monkeypatch.setattr(sys, 'argv', ['test', '-t', 'file1.pdf', 'file2.pdf'])
        cli = CLIHandler()
        converter = MagicMock()
        
        cli.execute(converter)
        
        converter.convert_all_unconverted.assert_not_called()
        converter.convert_specific_files.assert_called_once_with(['file1.pdf', 'file2.pdf'])
    
    def test_execute_target_single_file(self, monkeypatch):
        """Test execute with single target file"""
        monkeypatch.setattr(sys, 'argv', ['test', '-t', 'single.pdf'])
        cli = CLIHandler()
        converter = MagicMock()
        
        cli.execute(converter)
        
        converter.convert_specific_files.assert_called_once_with(['single.pdf'])
