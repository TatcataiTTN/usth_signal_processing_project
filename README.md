# USTH Signal Processing Project

**Course:** Signal Processing  
**Institution:** University of Science and Technology of Hanoi (USTH)  
**Department:** Space and Earth Sciences  
**Program:** Master Space - Astrophysics, Earth Observation, Satellite Technology  
**Academic Year:** 2025-2026

## 📋 Project Overview

This project implements numerical methods for signal analysis, covering two main problems:

1. **Detector Observation**: Numerical convolution of a Gaussian signal with an exponential impulse response
2. **Diffraction by a Grating**: Calculation of diffraction patterns using both classical FFT and Quantum Fourier Transform (QFT)

## 🎯 Key Features

- ✅ **Accurate Convolution**: FFT-based convolution with proper causality and amplitude scaling
- ✅ **Energy Conservation**: Validation of signal energy through convolution
- ✅ **Diffraction Analysis**: Fraunhofer diffraction for N=2, 10, 100 slits
- ✅ **Quantum Computing**: QFT implementation using Qiskit with exceptional accuracy (10⁻¹⁶ to 10⁻¹⁴ RMS error)
- ✅ **Comprehensive Report**: 50-page LaTeX report with all outputs and analysis

## 📁 Repository Structure

```
.
├── USTH_Signal_Analysis_Project_FIXED.ipynb  # Main Jupyter notebook
├── requirements.txt                           # Python dependencies
├── extract_notebook_outputs.py                # Script to extract outputs
├── report/                                    # LaTeX report source
│   ├── main.tex                              # Main LaTeX file
│   ├── main.pdf                              # Compiled PDF (50 pages)
│   ├── references.bib                        # Bibliography (23 references)
│   ├── compile.sh                            # Compilation script
│   ├── sections/                             # Report sections
│   │   ├── titlepage.tex
│   │   ├── introduction.tex
│   │   ├── problem1.tex
│   │   ├── problem1_part2.tex
│   │   ├── problem1_part3.tex
│   │   ├── problem2_basic.tex
│   │   ├── problem2_analysis.tex
│   │   ├── problem2_qft.tex
│   │   ├── conclusion.tex
│   │   └── appendix.tex
│   ├── figures/                              # Figures and images
│   │   ├── logo_usth.png
│   │   ├── logo_DSES.png
│   │   └── notebook/                         # 15 extracted figures
│   └── outputs/                              # Extracted outputs
│       ├── all_outputs.txt                   # 40 text outputs
│       └── notebook_figures.tex              # Auto-generated includes
└── README.md                                  # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Jupyter Notebook
- LaTeX distribution (for report compilation)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/TatcataiTTN/usth_signal_processing_project.git
cd usth_signal_processing_project
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Running the Notebook

```bash
jupyter notebook USTH_Signal_Analysis_Project_FIXED.ipynb
```

### Compiling the Report

```bash
cd report
./compile.sh
```

Or manually:
```bash
cd report
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## 📊 Key Results

### Problem 1: Detector Observation
- Convolution peak delay: 0.5 ms (exactly τ, the detector time constant)
- Peak amplitude: 0.000412 (matches theoretical prediction)
- Energy conservation validated

### Problem 2: Diffraction Analysis
- Classical FFT: Accurate diffraction patterns for N=2, 10, 100 slits
- Quantum QFT: Exceptional accuracy with RMS errors at machine precision level

| N slits | Qubits | Samples | RMS Error | Correlation |
|---------|--------|---------|-----------|-------------|
| 2 | 6 | 64 | 6.42×10⁻¹⁶ | 1.0000000000 |
| 10 | 15 | 32768 | 4.67×10⁻¹⁴ | 1.0000000000 |
| 100 | 6 | 64 | 1.05×10⁻¹⁵ | 1.0000000000 |

## 📚 Dependencies

- **NumPy** (≥1.21.0): Numerical operations
- **SciPy** (≥1.7.0): Signal processing (fftconvolve)
- **Matplotlib** (≥3.4.0): Visualization
- **Qiskit** (≥0.45.0): Quantum circuit simulation
- **Qiskit Aer** (≥0.13.0): High-performance quantum simulators

## 📖 Documentation

The complete report (`report/main.pdf`) includes:
- Detailed implementation of all 68 notebook cells
- All 40 text outputs with discussions
- All 15 figures with captions
- QFT error analysis at machine precision level
- 23 references (textbooks, papers, documentation, Stack Overflow)

## 🎓 Author

**Truong Tuan Nghia**  
Student ID: 2540017  
Master Space - Astrophysics, Earth Observation, Satellite Technology  
University of Science and Technology of Hanoi (USTH)

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

## 📄 License

This project is for academic purposes as part of the Signal Processing course at USTH.

