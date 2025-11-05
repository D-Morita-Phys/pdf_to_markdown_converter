"""
CLIHandler class for managing command-line interface operations
"""

import sys
import argparse

from .pdf_to_markdown_converter import PDFToMarkdownConverter


class CLIHandler:
    """
    Handles command-line interface operations for PDF to Markdown conversion
    
    Attributes:
        parser (argparse.ArgumentParser): Argument parser for CLI
        args (argparse.Namespace): Parsed command-line arguments
    """
    
    def __init__(self):
        """Initialize CLI handler with argument parser"""
        self.parser = self._create_parser()
        self.args = None
    
    def _create_parser(self) -> argparse.ArgumentParser:
        """
        Create and configure the argument parser
        
        Returns:
            argparse.ArgumentParser: Configured argument parser
        """
        parser = argparse.ArgumentParser(
            description="Convert PDF files to Markdown format",
            add_help=False
        )
        parser.add_argument(
            '-a', '--all',
            action='store_true',
            help='Convert all unconverted PDF files'
        )
        parser.add_argument(
            '-t', '--target',
            nargs='+',
            help='Specify PDF files to convert'
        )
        parser.add_argument(
            '-h', '--help',
            action='store_true',
            help='Display usage'
        )
        return parser
    
    def parse_args(self) -> argparse.Namespace:
        """
        Parse command-line arguments
        
        Returns:
            argparse.Namespace: Parsed arguments
        """
        self.args = self.parser.parse_args()
        return self.args
    
    def show_usage(self):
        """Display usage instructions"""
        usage = """
PDF to Markdown Conversion Script
=====================================

Usage:
    python main/convert_pdf_to_md.py             # Display this usage
    python main/convert_pdf_to_md.py -a           # Convert all unconverted PDFs
    python main/convert_pdf_to_md.py -t file1.pdf file2.pdf  # Convert specified PDFs only

Options:
    -a, --all       Convert all unconverted PDF files
    -t, --target    Specify PDF files to convert (multiple files allowed)
    -h, --help      Display this help message

Examples:
    # Convert all unconverted PDFs
    python main/convert_pdf_to_md.py -a

    # Convert specific PDF files only
    python main/convert_pdf_to_md.py -t paper1.pdf paper2.pdf

    # File names can be specified without extension
    python main/convert_pdf_to_md.py -t paper1 paper2

Notes:
    - PDF directory and Markdown directory are specified in config/config.json
    - Existing Markdown files will be overwritten
    """
        print(usage)
    
    def execute(self, converter: PDFToMarkdownConverter):
        """
        Execute the appropriate action based on parsed arguments
        
        Args:
            converter (PDFToMarkdownConverter): Converter instance to use
        """
        # Display usage if no arguments
        if len(sys.argv) == 1:
            self.show_usage()
            return
        
        # Parse arguments
        self.parse_args()
        
        # Display help
        if self.args.help:
            self.show_usage()
            return
        
        # Execute based on options
        if self.args.all:
            # Convert all unconverted PDFs
            converter.convert_all_unconverted()
        elif self.args.target:
            # Convert specified PDFs only
            converter.convert_specific_files(self.args.target)
        else:
            self.show_usage()
