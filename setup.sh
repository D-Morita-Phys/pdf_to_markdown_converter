#!/bin/bash
# Setup script for PDF to Markdown Converter

echo "Setting up PDF to Markdown Converter..."
echo

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "Error: uv is not installed."
    echo "Please install uv first: https://github.com/astral-sh/uv"
    exit 1
fi

# Create virtual environment
echo "Creating virtual environment..."
uv venv

# Activate and install dependencies
echo "Installing dependencies..."
source .venv/bin/activate
uv pip install 'markitdown[all]'

echo
echo "Setup completed successfully!"
echo
echo "To use the converter:"
echo "  1. Activate the virtual environment:"
echo "     source .venv/bin/activate"
echo
echo "  2. Run the script:"
echo "     python main/convert_pdf_to_md.py -h"
echo
