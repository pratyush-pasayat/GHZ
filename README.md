# First Quantum Circuit & GHZ State
Beginner project 1, Quantum Computing Virtual Internship

## Run the notebook
Upload GHZ.ipynb at https://colab.research.google.com/ and choose Runtime > Run all. It contains the code, reference outputs and a follow-up experiment. The installation cell needs internet access. Use a fresh Python 3.12 runtime if packages conflict.

## Run locally
From the extracted folder in Terminal, use Python 3.12.

    python3.12 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python ghz.py

On Windows use .venv/Scripts/python.exe. Running the script replaces counts.csv, the two circuit PNGs and comparison.png. The CSV stores every possible string, including zero counts. The reference run uses seed 42 and 1,024 shots per circuit.

## Explain the result
Each qubit starts in zero. The Hadamard on q0 creates two terms with equal amplitudes. In q2 q1 q0 order, these are 000 and 001. The first CNOT changes 001 to 011. The second changes 011 to 111. The 000 term survives both gates. Squaring each amplitude gives 1/2.

A shot measures all three qubits once. Each individual bit looks random over many shots while all three agree within every ideal GHZ shot. The control leaves q2 untouched. The simulator checks the state before measurement and rejects unexpected strings or incorrect totals. A classical mixture could match the same histogram. A physical experiment would need extra measurements to establish coherence.

## Sources and disclosure
Quantum Computing Projects Handbook, Project 1, pages 1–3. Project Submission Guidelines, Quantum Computing Virtual Internship, sections 1–5. Software references include https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.primitives.StatevectorSampler and https://matplotlib.org/stable/ .
OpenAI Codex generated the code and documentation, ran the reference simulation and created the presentation. Individual observations should reflect the intern's own experiments.
