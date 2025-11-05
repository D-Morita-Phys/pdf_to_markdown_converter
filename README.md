# PDF to Markdown Converter

A Python application for converting PDF files to Markdown format using the `markitdown` library.

## Overview

This tool automatically converts PDF files in a specified directory to Markdown format. It supports both batch conversion and selective file conversion, and can automatically skip already converted files.

## Project Structure

```
pdf_to_md_converter/
├── config/
│   └── config.json          # Configuration file for directory paths
├── main/
│   └── convert_pdf_to_md.py # Main entry point
├── src/
│   ├── __init__.py          # Package initialization
│   ├── cli_handler.py       # Command-line interface handler
│   ├── conversion_result.py # Conversion result data class
│   ├── conversion_stats.py  # Conversion statistics tracker
│   ├── file_validator.py    # File validation utilities
│   └── pdf_to_markdown_converter.py  # Main converter class
├── tests/                   # Test files
├── pyproject.toml           # Project configuration file
├── setup.sh                 # Setup script for Linux/macOS
└── README.md                # This file
```

## Requirements

- **Python 3.10 or higher**
- **[uv](https://github.com/astral-sh/uv) package manager**

If you haven't installed uv yet, you can install it with the following command:

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Installation

### Method 1: Using Setup Script (Recommended for Linux/macOS)

1. **Navigate to the project directory**

   ```bash
   cd pdf_to_md_converter
   ```

2. **Make the setup script executable**

   ```bash
   chmod +x setup.sh
   ```

3. **Run the setup script**

   ```bash
   ./setup.sh
   ```

   This script automatically performs the following:
   - Checks if uv is installed
   - Creates a virtual environment (`.venv`)
   - Installs required packages (`markitdown[all]`)

4. **Activate the virtual environment**

   ```bash
   source .venv/bin/activate
   ```

### Method 2: Manual Installation (All OS)

1. **Navigate to the project directory**

   ```bash
   cd pdf_to_md_converter
   ```

2. **Create a virtual environment**

   ```bash
   uv venv
   ```

3. **Activate the virtual environment**

   ```bash
   # macOS/Linux
   source .venv/bin/activate

   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1

   # Windows (Command Prompt)
   .venv\Scripts\activate.bat
   ```

4. **Install dependencies**

   ```bash
   uv pip install 'markitdown[all]'
   ```

### Method 3: Development Mode Installation (For Developers)

For developers who need testing and code formatting tools:

```bash
# Create and activate virtual environment
uv venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install project in development mode
uv pip install -e ".[dev]"
```

Or more simply:

```bash
uv sync --extra dev
```

## Configuration

### Setting up the Configuration File

1. **Copy the sample file**

   ```bash
   cp config/config.sample.json config/config.json
   ```

2. **Edit the configuration file**

   Open `config/config.json` and set your PDF and Markdown directory paths:

   ```json
   {
     "pdf_dir": "../pdf",
     "markdown_dir": "../markdown",
     "description": "Configuration file for PDF to Markdown converter. Paths are relative to the config directory."
   }
   ```

### Path Specification

- **Relative paths**: Paths relative to the `config/` directory (e.g., `../pdf`)
- **Absolute paths**: System absolute paths (e.g., `/Users/username/Documents/pdf`)

Both formats are supported

## Usage

### Display Help

Run without arguments or use the `-h` option:

```bash
python main/convert_pdf_to_md.py
```

or

```bash
python main/convert_pdf_to_md.py -h
```

### Convert All Unconverted PDFs

Use the `-a` (`--all`) option:

```bash
python main/convert_pdf_to_md.py -a
```

This command performs the following:

1. Scans all PDF files in the PDF directory
2. Checks which files have already been converted
3. Converts only the unconverted files

### Convert Specific PDFs

Use the `-t` (`--target`) option to specify files to convert:

```bash
python main/convert_pdf_to_md.py -t paper1.pdf paper2.pdf
```

The `.pdf` extension can be omitted:

```bash
python main/convert_pdf_to_md.py -t paper1 paper2
```

## Features

- **Automatic Detection**: Identifies unconverted PDF files by comparing with existing Markdown files
- **Batch Processing**: Convert all unconverted files at once with the `-a` option
- **Selective Conversion**: Convert specific files with the `-t` option
- **Detailed Statistics**: Tracks conversion statistics with successful and failed file names
- **Error Handling**: Gracefully handles conversion errors and continues processing remaining files
- **Object-Oriented Design**: Modular architecture with separation of concerns

## Class Architecture

### ConversionStats

Tracks conversion statistics including lists of successful and failed file conversions.

### ConversionResult

Data class representing the result of a conversion operation with success status and statistics.

### FileValidator

Provides utility methods for file validation and path operations.

### PDFToMarkdownConverter

Main converter class that manages the conversion process.

### CLIHandler

Handles command-line argument parsing and execution flow.

## Development

### Install Development Dependencies

Install development packages including testing, code formatting, and type checking tools:

```bash
uv pip install -e ".[dev]"
```

### Run Tests

Run tests using pytest:

```bash
pytest
```

Run with coverage report:

```bash
pytest --cov=src --cov-report=term
```

### Code Formatting

Format code using black:

```bash
black src/ main/
```

### Type Checking

Run type checking using mypy:

```bash
mypy src/ main/
```

## License

This project is released under the MIT License.

## Author

D-Morita-Phys

## Version

1.0.0
