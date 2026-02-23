from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import sys

def find_peak(qasm_path, shots=400):
    qc = QuantumCircuit.from_qasm_file(qasm_path)
    qc.measure_all()

    sim = AerSimulator(method="matrix_product_state")
    result = sim.run(qc, shots=shots).result()

    counts = result.get_counts()
    peak = max(counts, key=counts.get)
    return peak


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python solve_peak.py <qasm_file>")
        sys.exit(1)

    qasm_file = sys.argv[1]
    answer = find_peak(qasm_file)

    print("Peak bitstring:", answer)
