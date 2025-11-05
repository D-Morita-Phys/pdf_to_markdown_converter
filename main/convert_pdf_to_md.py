#!/usr/bin/env python3
"""
Main script for PDF to Markdown conversion

This script loads configuration from config.json and executes the conversion
based on command-line arguments.
"""

import sys
import json
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src import PDFToMarkdownConverter, CLIHandler


def load_config() -> dict:
    """
    Load configuration from config.json
    
    Returns:
        dict: Configuration dictionary containing pdf_dir and markdown_dir
    
    Raises:
        FileNotFoundError: If config.json is not found
        json.JSONDecodeError: If config.json is invalid
    """
    config_path = Path(__file__).parent.parent / 'config' / 'config.json'
    
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
    
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    return config


def resolve_paths(config: dict, config_dir: Path) -> tuple[Path, Path]:
    """
    Resolve relative paths from config to absolute paths
    
    Args:
        config (dict): Configuration dictionary
        config_dir (Path): Directory containing config.json
    
    Returns:
        tuple[Path, Path]: Tuple of (pdf_dir, markdown_dir) as absolute paths
    """
    pdf_dir = config_dir / config['pdf_dir']
    markdown_dir = config_dir / config['markdown_dir']
    
    # Resolve to absolute paths
    pdf_dir = pdf_dir.resolve()
    markdown_dir = markdown_dir.resolve()
    
    return pdf_dir, markdown_dir


def main():
    """Main entry point for the application"""
    try:
        # Load configuration
        config = load_config()
        config_dir = Path(__file__).parent.parent / 'config'
        
        # Resolve paths
        pdf_dir, markdown_dir = resolve_paths(config, config_dir)
        
        # Create converter instance
        converter = PDFToMarkdownConverter(pdf_dir, markdown_dir)
        
        # Create CLI handler and execute
        cli = CLIHandler()
        cli.execute(converter)
    
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in config file: {e}")
        sys.exit(1)
    
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
