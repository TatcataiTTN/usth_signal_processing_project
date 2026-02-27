#!/bin/bash

# Compile LaTeX report with proper references
# This script runs pdflatex multiple times and bibtex for proper cross-references

echo "=========================================="
echo "Compiling USTH Signal Analysis Report"
echo "=========================================="

cd "/Users/tuannghiat/Downloads/USTH Midterm Signal Processing/report"

echo ""
echo "Step 1: First pdflatex run (generate aux files)..."
pdflatex -interaction=nonstopmode main.tex

echo ""
echo "Step 2: Running bibtex (if bibliography exists)..."
bibtex main || echo "No bibliography found, skipping bibtex"

echo ""
echo "Step 3: Second pdflatex run (resolve references)..."
pdflatex -interaction=nonstopmode main.tex

echo ""
echo "Step 4: Third pdflatex run (finalize)..."
pdflatex -interaction=nonstopmode main.tex

echo ""
echo "=========================================="
echo "Compilation complete!"
echo "Output: main.pdf"
echo "=========================================="

# Open PDF if on macOS
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo ""
    echo "Opening PDF..."
    open main.pdf
fi

