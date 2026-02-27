#!/usr/bin/env python3
"""
Extract all outputs and images from Jupyter notebook
Saves to report/outputs/ and report/figures/
"""

import json
import base64
import os
from pathlib import Path

# Paths
notebook_path = "USTH_Signal_Analysis_Project_FIXED.ipynb"
output_dir = Path("report/outputs")
figures_dir = Path("report/figures/notebook")

# Create directories
output_dir.mkdir(parents=True, exist_ok=True)
figures_dir.mkdir(parents=True, exist_ok=True)

# Load notebook
with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

print(f"Processing notebook: {notebook_path}")
print(f"Total cells: {len(notebook['cells'])}")

# Counters
text_outputs = []
image_count = 0
cell_count = 0

# Process each cell
for cell_idx, cell in enumerate(notebook['cells']):
    cell_count += 1
    
    # Get cell type
    cell_type = cell.get('cell_type', 'unknown')
    
    # Get cell source (first line for identification)
    source = ''.join(cell.get('source', []))
    first_line = source.split('\n')[0][:80] if source else "(empty)"
    
    # Process outputs
    if 'outputs' in cell and cell['outputs']:
        for output_idx, output in enumerate(cell['outputs']):
            output_type = output.get('output_type', 'unknown')
            
            # Text outputs (stdout, stderr, execute_result)
            if output_type in ['stream', 'execute_result']:
                if 'text' in output:
                    text_content = ''.join(output['text'])
                    text_outputs.append({
                        'cell': cell_count,
                        'cell_desc': first_line,
                        'type': output_type,
                        'content': text_content
                    })
            
            # Display data (images, plots)
            if 'data' in output:
                data = output['data']
                
                # PNG images
                if 'image/png' in data:
                    image_count += 1
                    img_data = data['image/png']
                    img_filename = f"cell_{cell_count:03d}_output_{output_idx+1}.png"
                    img_path = figures_dir / img_filename
                    
                    # Decode and save
                    with open(img_path, 'wb') as img_file:
                        img_file.write(base64.b64decode(img_data))
                    
                    print(f"  Saved image: {img_filename} (Cell {cell_count})")
                
                # Text/plain output
                if 'text/plain' in data:
                    text_content = ''.join(data['text/plain'])
                    text_outputs.append({
                        'cell': cell_count,
                        'cell_desc': first_line,
                        'type': 'display_data',
                        'content': text_content
                    })

# Save text outputs to file
output_file = output_dir / "all_outputs.txt"
with open(output_file, 'w', encoding='utf-8') as f:
    f.write("=" * 80 + "\n")
    f.write("ALL NOTEBOOK OUTPUTS\n")
    f.write("=" * 80 + "\n\n")
    
    for item in text_outputs:
        f.write(f"\n{'='*80}\n")
        f.write(f"CELL {item['cell']}: {item['cell_desc']}\n")
        f.write(f"Type: {item['type']}\n")
        f.write(f"{'-'*80}\n")
        f.write(item['content'])
        f.write(f"\n{'='*80}\n\n")

print(f"\n{'='*80}")
print(f"SUMMARY:")
print(f"{'='*80}")
print(f"Total cells processed: {cell_count}")
print(f"Text outputs saved: {len(text_outputs)}")
print(f"Images saved: {image_count}")
print(f"\nOutput file: {output_file}")
print(f"Images directory: {figures_dir}")
print(f"{'='*80}")

# Create LaTeX include file for images
latex_file = output_dir / "notebook_figures.tex"
with open(latex_file, 'w', encoding='utf-8') as f:
    f.write("% Auto-generated LaTeX file for notebook figures\n\n")
    
    for i in range(1, image_count + 1):
        # Find the actual filename
        img_files = sorted(figures_dir.glob(f"cell_*_output_*.png"))
        if i <= len(img_files):
            img_file = img_files[i-1]
            cell_num = img_file.stem.split('_')[1]
            
            f.write(f"% Cell {cell_num}\n")
            f.write(f"\\begin{{figure}}[H]\n")
            f.write(f"    \\centering\n")
            f.write(f"    \\includegraphics[width=0.9\\textwidth]{{figures/notebook/{img_file.name}}}\n")
            f.write(f"    \\caption{{Output from Cell {cell_num}}}\n")
            f.write(f"    \\label{{fig:cell{cell_num}}}\n")
            f.write(f"\\end{{figure}}\n\n")

print(f"\nLaTeX include file created: {latex_file}")
print(f"Use \\input{{outputs/notebook_figures.tex}} in your LaTeX document")

