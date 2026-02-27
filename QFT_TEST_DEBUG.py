"""
Test script to debug QFT decomposition issue
Based on Stack Overflow: https://quantumcomputing.stackexchange.com/questions/34396
"""

import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import QFT
from qiskit_aer import AerSimulator

print("="*60)
print("QFT DECOMPOSITION TEST")
print("="*60)

# Test signal
N_toy = 8
n_qubits = int(np.log2(N_toy))
signal_toy = np.array([1, 1, 0, 0, 1, 1, 0, 0], dtype=float)
signal_normalized = signal_toy / np.linalg.norm(signal_toy)

print(f"\nToy Example: N = {N_toy} points ({n_qubits} qubits)")
print(f"Input signal: {signal_toy}")

# Test 1: Original method (FAILS)
print("\n" + "="*60)
print("TEST 1: Original method (qc.decompose() once)")
print("="*60)
try:
    qc1 = QuantumCircuit(n_qubits)
    init_gate = qc1.initialize(signal_normalized, range(n_qubits))
    qc1 = qc1.decompose()  # Decompose once
    
    qft_gate = QFT(n_qubits, do_swaps=True)
    qft_decomposed = qft_gate.decompose()
    qc1.append(qft_decomposed, range(n_qubits))
    qc1.save_statevector()
    
    backend = AerSimulator()
    job = backend.run(qc1)
    result = job.result()
    print("✓ SUCCESS!")
except Exception as e:
    print(f"✗ FAILED: {e}")

# Test 2: Multiple decompose (SHOULD WORK)
print("\n" + "="*60)
print("TEST 2: Multiple decompose (reps=3)")
print("="*60)
try:
    qc2 = QuantumCircuit(n_qubits)
    init_gate = qc2.initialize(signal_normalized, range(n_qubits))
    
    # CRITICAL FIX: Decompose multiple times!
    # Reference: https://quantumcomputing.stackexchange.com/questions/34396
    qc2 = qc2.decompose(reps=3)  # Decompose 3 times
    
    qft_gate = QFT(n_qubits, do_swaps=True)
    qft_decomposed = qft_gate.decompose()
    qc2.append(qft_decomposed, range(n_qubits))
    qc2.save_statevector()
    
    backend = AerSimulator()
    job = backend.run(qc2)
    result = job.result()
    statevector = result.get_statevector()
    
    print("✓ SUCCESS!")
    print(f"Statevector shape: {statevector.data.shape}")
    print(f"First 3 values: {statevector.data[:3]}")
except Exception as e:
    print(f"✗ FAILED: {e}")

# Test 3: Different reps values
print("\n" + "="*60)
print("TEST 3: Testing different reps values")
print("="*60)
for reps in [1, 2, 3, 4, 5]:
    try:
        qc = QuantumCircuit(n_qubits)
        qc.initialize(signal_normalized, range(n_qubits))
        qc = qc.decompose(reps=reps)
        
        qft_gate = QFT(n_qubits, do_swaps=True)
        qft_decomposed = qft_gate.decompose()
        qc.append(qft_decomposed, range(n_qubits))
        qc.save_statevector()
        
        backend = AerSimulator()
        job = backend.run(qc)
        result = job.result()
        
        print(f"  reps={reps}: ✓ SUCCESS")
    except Exception as e:
        print(f"  reps={reps}: ✗ FAILED - {str(e)[:50]}")

# Test 4: Decompose BOTH initialize and QFT multiple times
print("\n" + "="*60)
print("TEST 4: Decompose BOTH initialize AND QFT (reps=6)")
print("="*60)
try:
    qc4 = QuantumCircuit(n_qubits)
    qc4.initialize(signal_normalized, range(n_qubits))

    qft_gate = QFT(n_qubits, do_swaps=True)
    qc4.append(qft_gate, range(n_qubits))

    # CRITICAL FIX: Decompose the ENTIRE circuit multiple times!
    # This decomposes both initialize() and QFT() to basic gates
    qc4 = qc4.decompose(reps=6)
    qc4.save_statevector()

    backend = AerSimulator()
    job = backend.run(qc4)
    result = job.result()
    statevector = result.get_statevector()

    print("✓ SUCCESS!")
    print(f"Statevector shape: {statevector.data.shape}")
    print(f"First 3 values: {statevector.data[:3]}")
except Exception as e:
    print(f"✗ FAILED: {e}")

# Test 5: Find minimum reps needed
print("\n" + "="*60)
print("TEST 5: Finding minimum reps needed")
print("="*60)
for reps in range(1, 10):
    try:
        qc = QuantumCircuit(n_qubits)
        qc.initialize(signal_normalized, range(n_qubits))

        qft_gate = QFT(n_qubits, do_swaps=True)
        qc.append(qft_gate, range(n_qubits))

        qc = qc.decompose(reps=reps)
        qc.save_statevector()

        backend = AerSimulator()
        job = backend.run(qc)
        result = job.result()

        print(f"  reps={reps}: ✓ SUCCESS")
        break  # Found minimum!
    except Exception as e:
        print(f"  reps={reps}: ✗ FAILED - {str(e)[:40]}")

print("\n" + "="*60)
print("UPDATED CONCLUSION:")
print("="*60)
print("Need to decompose the ENTIRE circuit (with both initialize")
print("and QFT) multiple times using qc.decompose(reps=N)")
print("where N is typically 6 or more.")
print("="*60)

