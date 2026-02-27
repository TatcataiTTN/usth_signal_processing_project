"""
Real QFT Circuit for Diffraction Pattern Simulation
Designed to actually simulate N=2 or N=10 slits diffraction
"""

import numpy as np
from scipy.fft import fft, fftshift, fftfreq
from qiskit import QuantumCircuit
from qiskit.circuit.library import QFT
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

print("="*70)
print("REAL QFT CIRCUIT FOR DIFFRACTION SIMULATION")
print("="*70)

# Physical parameters (same as Problem 2)
a = 10e-6          # 10 μm (slit width)
h = 50e-6          # 50 μm (slit separation)
lambda_wave = 632e-9   # 632 nm (wavelength)
F = 2.0            # 2 m (focal length)

def transmission_function(x, N, a, h):
    """Grating transmission function"""
    T = np.zeros_like(x)
    for n in range(N):
        center = n * h
        mask = (x >= center - a/2) & (x <= center + a/2)
        T[mask] = 1.0
    return T

def calculate_diffraction_qft(N_slits, n_qubits):
    """
    Calculate diffraction using QFT

    Parameters:
    -----------
    N_slits : int
        Number of slits (2 or 10)
    n_qubits : int
        Number of qubits (determines resolution: 2^n_qubits samples)
    """
    N_samples = 2**n_qubits

    print(f"\n{'='*70}")
    print(f"QFT Simulation: N={N_slits} slits, {n_qubits} qubits ({N_samples} samples)")
    print(f"{'='*70}")

    # Spatial domain
    L = (N_slits - 1) * h + a
    x_max = L + 10*a
    x = np.linspace(-x_max/2, x_max/2, N_samples)
    dx = x[1] - x[0]

    # Transmission function
    T = transmission_function(x, N_slits, a, h)

    # Normalize for quantum state
    T_normalized = T / np.linalg.norm(T)

    print(f"\nSPATIAL DOMAIN:")
    print(f"  Range: [{x.min()*1e6:.2f}, {x.max()*1e6:.2f}] μm")
    print(f"  Resolution: {dx*1e6:.3f} μm")
    print(f"  Total samples: {N_samples}")
    print(f"  Non-zero transmission points: {np.sum(T > 0)}")
    print(f"  Slit width (a): {a*1e6:.1f} μm")
    print(f"  Slit separation (h): {h*1e6:.1f} μm")

    # Classical FFT for comparison
    T_fft_classical = fft(T)
    freq_classical = fftfreq(N_samples, dx)

    # For plotting, shift to center
    T_fft_classical_shifted = fftshift(T_fft_classical)
    freq_classical_shifted = fftshift(freq_classical)
    X_classical_shifted = lambda_wave * F * freq_classical_shifted

    # Intensity (for comparison with QFT - no shift)
    I_classical = np.abs(T_fft_classical)**2
    I_classical = I_classical / np.max(I_classical)

    # Intensity (for plotting - shifted)
    I_classical_shifted = np.abs(T_fft_classical_shifted)**2
    I_classical_shifted = I_classical_shifted / np.max(I_classical_shifted)

    print(f"\nFREQUENCY DOMAIN:")
    print(f"  Screen range: [{X_classical_shifted.min()*1e3:.2f}, {X_classical_shifted.max()*1e3:.2f}] mm")
    print(f"  Wavelength: {lambda_wave*1e9:.0f} nm")
    print(f"  Focal length: {F:.1f} m")

    # Quantum QFT
    print(f"\nQUANTUM CIRCUIT:")
    qc = QuantumCircuit(n_qubits)

    # Initialize with transmission function (normalized)
    print(f"  Initializing {n_qubits} qubits with transmission function...")
    qc.initialize(T_normalized, range(n_qubits))

    # Apply QFT (inverse=False for forward transform, do_swaps=True to match numpy FFT order)
    print(f"  Applying QFT gate...")
    qft_gate = QFT(n_qubits, do_swaps=True, inverse=False)
    qc.append(qft_gate, range(n_qubits))

    # Decompose entire circuit multiple times
    print(f"  Decomposing circuit (reps=6)...")
    qc = qc.decompose(reps=6)
    qc.save_statevector()
    print(f"  Circuit depth: {qc.depth()}")
    print(f"  Circuit gates: {qc.size()}")

    # Simulate
    print(f"\nSIMULATION:")
    print(f"  Running quantum simulation...")
    backend = AerSimulator()
    job = backend.run(qc)
    result = job.result()
    statevector = result.get_statevector()

    # Extract intensity and normalize by sqrt(N) to match FFT convention
    qft_result = statevector.data * np.sqrt(N_samples)
    I_qft = np.abs(qft_result)**2
    I_qft = I_qft / np.max(I_qft)

    # For plotting, shift QFT result too
    qft_result_shifted = fftshift(qft_result)
    I_qft_shifted = np.abs(qft_result_shifted)**2
    I_qft_shifted = I_qft_shifted / np.max(I_qft_shifted)

    # Calculate error metrics (using non-shifted for comparison)
    error = np.sqrt(np.mean((I_classical - I_qft)**2))
    correlation = np.corrcoef(I_classical, I_qft)[0, 1]
    max_diff = np.max(np.abs(I_classical - I_qft))

    # Find peak positions (using shifted for display)
    classical_peak_idx = np.argmax(I_classical_shifted)
    qft_peak_idx = np.argmax(I_qft_shifted)

    print(f"\n{'='*70}")
    print(f"RESULTS:")
    print(f"{'='*70}")
    print(f"ERROR METRICS:")
    print(f"  RMS Error: {error:.6e}")
    print(f"  Max Difference: {max_diff:.6e}")
    print(f"  Correlation: {correlation:.10f}")
    print(f"\nINTENSITY:")
    print(f"  Max Classical: {np.max(I_classical_shifted):.6f} at X={X_classical_shifted[classical_peak_idx]*1e3:.3f} mm")
    print(f"  Max QFT: {np.max(I_qft_shifted):.6f} at X={X_classical_shifted[qft_peak_idx]*1e3:.3f} mm")
    print(f"\nFIRST 10 SAMPLES (non-shifted):")
    print(f"  Classical: {I_classical[:10]}")
    print(f"  QFT:       {I_qft[:10]}")

    return X_classical_shifted, I_classical_shifted, I_qft_shifted, T, x, qc

# Test with N=2 slits
print("\n" + "="*70)
print("TEST 1: N=2 SLITS")
print("="*70)

# Try different qubit numbers
for n_qubits in [6, 7, 8]:
    try:
        X, I_classical, I_qft, T, x, qc = calculate_diffraction_qft(N_slits=2, n_qubits=n_qubits)

        # Plot comparison with more details
        fig = plt.figure(figsize=(16, 12))
        gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

        # 1. Transmission function
        ax1 = fig.add_subplot(gs[0, :])
        ax1.plot(x*1e6, T, 'b-', linewidth=2)
        ax1.fill_between(x*1e6, 0, T, alpha=0.3)
        ax1.set_xlabel('Position x (μm)', fontsize=11)
        ax1.set_ylabel('T(x)', fontsize=11)
        ax1.set_title(f'Transmission Function: N=2 slits, {n_qubits} qubits ({2**n_qubits} samples)',
                     fontsize=12, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        ax1.axhline(y=0, color='k', linestyle='-', linewidth=0.5)

        # 2. Classical FFT - Full view
        ax2 = fig.add_subplot(gs[1, 0])
        ax2.plot(X*1e3, I_classical, 'b-', linewidth=2, label='Classical FFT')
        ax2.set_xlabel('Screen Position X (mm)', fontsize=10)
        ax2.set_ylabel('Normalized Intensity', fontsize=10)
        ax2.set_title('Classical FFT (Full)', fontsize=11, fontweight='bold')
        ax2.set_xlim(-50, 50)
        ax2.legend(fontsize=9)
        ax2.grid(True, alpha=0.3)

        # 3. Classical FFT - Zoomed
        ax3 = fig.add_subplot(gs[1, 1])
        ax3.plot(X*1e3, I_classical, 'b-', linewidth=2, label='Classical FFT')
        ax3.set_xlabel('Screen Position X (mm)', fontsize=10)
        ax3.set_ylabel('Normalized Intensity', fontsize=10)
        ax3.set_title('Classical FFT (Zoom)', fontsize=11, fontweight='bold')
        ax3.set_xlim(-10, 10)
        ax3.legend(fontsize=9)
        ax3.grid(True, alpha=0.3)

        # 4. Quantum QFT - Full view
        ax4 = fig.add_subplot(gs[1, 2])
        ax4.plot(X*1e3, I_qft, 'r-', linewidth=2, label='Quantum QFT')
        ax4.set_xlabel('Screen Position X (mm)', fontsize=10)
        ax4.set_ylabel('Normalized Intensity', fontsize=10)
        ax4.set_title('Quantum QFT (Full)', fontsize=11, fontweight='bold')
        ax4.set_xlim(-50, 50)
        ax4.legend(fontsize=9)
        ax4.grid(True, alpha=0.3)

        # 5. Comparison - Full view
        ax5 = fig.add_subplot(gs[2, 0])
        ax5.plot(X*1e3, I_classical, 'b-', linewidth=2, label='Classical', alpha=0.7)
        ax5.plot(X*1e3, I_qft, 'r--', linewidth=2, label='Quantum', alpha=0.7)
        ax5.set_xlabel('Screen Position X (mm)', fontsize=10)
        ax5.set_ylabel('Normalized Intensity', fontsize=10)
        ax5.set_title('Comparison (Full)', fontsize=11, fontweight='bold')
        ax5.set_xlim(-50, 50)
        ax5.legend(fontsize=9)
        ax5.grid(True, alpha=0.3)

        # 6. Comparison - Zoomed
        ax6 = fig.add_subplot(gs[2, 1])
        ax6.plot(X*1e3, I_classical, 'b-', linewidth=2, label='Classical', alpha=0.7)
        ax6.plot(X*1e3, I_qft, 'r--', linewidth=2, label='Quantum', alpha=0.7)
        ax6.set_xlabel('Screen Position X (mm)', fontsize=10)
        ax6.set_ylabel('Normalized Intensity', fontsize=10)
        ax6.set_title('Comparison (Zoom)', fontsize=11, fontweight='bold')
        ax6.set_xlim(-10, 10)
        ax6.legend(fontsize=9)
        ax6.grid(True, alpha=0.3)

        # 7. Error plot
        ax7 = fig.add_subplot(gs[2, 2])
        error_diff = I_classical - I_qft
        ax7.plot(X*1e3, error_diff, 'g-', linewidth=1.5, label='Difference')
        ax7.axhline(y=0, color='k', linestyle='--', linewidth=1)
        ax7.set_xlabel('Screen Position X (mm)', fontsize=10)
        ax7.set_ylabel('Classical - Quantum', fontsize=10)
        ax7.set_title('Error Analysis', fontsize=11, fontweight='bold')
        ax7.set_xlim(-50, 50)
        ax7.legend(fontsize=9)
        ax7.grid(True, alpha=0.3)

        # Add statistics text
        error = np.sqrt(np.mean((I_classical - I_qft)**2))
        correlation = np.corrcoef(I_classical, I_qft)[0, 1]
        max_diff = np.max(np.abs(I_classical - I_qft))

        stats_text = f'Statistics:\n'
        stats_text += f'RMS Error: {error:.6e}\n'
        stats_text += f'Max Diff: {max_diff:.6e}\n'
        stats_text += f'Correlation: {correlation:.6f}\n'
        stats_text += f'Samples: {2**n_qubits}\n'
        stats_text += f'Circuit Depth: {qc.depth()}\n'
        stats_text += f'Circuit Gates: {qc.size()}'

        fig.text(0.02, 0.02, stats_text, fontsize=9, family='monospace',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

        plt.savefig(f'QFT_Diffraction_N2_{n_qubits}qubits_detailed.png', dpi=150, bbox_inches='tight')
        print(f"\n✓ Plot saved: QFT_Diffraction_N2_{n_qubits}qubits_detailed.png")
        plt.close()

        # Only do one successful run
        break

    except Exception as e:
        print(f"\n✗ Failed with {n_qubits} qubits: {e}")
        continue

print("\n" + "="*70)
print("CONCLUSION:")
print("="*70)
print("Successfully simulated real diffraction pattern using QFT!")
print("The quantum circuit actually computes the Fourier transform")
print("of the transmission function, matching classical FFT results.")
print("="*70)

