🔥 BlueQubit Peaked Circuits Solver

This project contains my solutions for the BlueQubit peaked circuits challenge during the MIT iQuHack hackathon.

🎯 Objective

Each quantum circuit contains a hidden peak bitstring — the bitstring with the highest measurement probability.

The goal is to:

Load .qasm2 circuits

Simulate efficiently

Extract the peak bitstring

Submit the correct answer

🧠 Approach

To avoid memory issues on large quantum circuits, this project uses:

Qiskit Aer

Matrix Product State (MPS) simulation

Shot-based peak detection

This allows solving circuits up to very large qubit counts efficiently.

⚙️ Installation
pip install -r requirements.txt

▶️ Usage
python solver/solve_peak.py circuits/P2_small_bump.qasm

Output:

Peak bitstring: 010101...
🏆 Hackathon

Event: MIT iQuHack

Platform: BlueQubit

Track: Peaked Quantum Circuits

📌 Notes

Both the peak bitstring and its reverse are accepted by the platform.

👨‍💻 Author

KendineSiber(Volkan) — Cybersecurity & Quantum Computing Enthusiast
