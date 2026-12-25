"""First Quantum Circuit & GHZ State. Run with Python 3.12."""
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt
import csv

def build(link=True):
    qc = QuantumCircuit(3, 3)
    qc.h(0)             # Give q0 equal amplitudes for 0 and 1.
    qc.cx(0, 1)         # Flip q1 on the branch where q0 is 1.
    if link:
        qc.cx(1, 2)     # Include q2 in the shared state.
    return qc

def run(link, shots, seed):
    qc = build(link)
    # Check amplitudes before measuring, including the relative sign.
    state = Statevector.from_instruction(qc)
    high = '111' if link else '011'
    target = (Statevector.from_label('000') + Statevector.from_label(high)) / 2**0.5
    assert state.equiv(target)
    qc.measure(range(3), range(3))
    sampler = StatevectorSampler(seed=seed)
    result = sampler.run([qc], shots=shots).result()[0]
    counts = result.data.c.get_counts()
    assert sum(counts.values()) == shots
    assert set(counts) <= {'000', high}
    return qc, counts

# Experiment settings
shots = 1024
seed = 42
labels = [format(i, '03b') for i in range(8)]
runs = {}
for link, name in [(True, 'GHZ'), (False, 'Control')]:
    circuit, counts = run(link, shots, seed)
    runs[name] = [counts.get(k, 0) for k in labels]
    print(name, dict(sorted(counts.items())))
    print(circuit.draw('text'))
    drawing = circuit.draw('mpl', style='iqp')
    drawing.savefig(name + '_circuit.png', dpi=200, bbox_inches='tight')
    plt.close(drawing)

# Save every outcome, including zeros.
with open('counts.csv', 'w', newline='') as file:
    out = csv.writer(file)
    out.writerow(['q2q1q0', 'GHZ', 'Control'])
    out.writerows(zip(labels, *runs.values()))

fig, axes = plt.subplots(1, 2, figsize=(11, 3.7), layout='constrained')
for ax, (name, values), color in zip(axes, runs.items(), ['#005d68', '#5945ad']):
    bars = ax.bar(labels, values, color=color)
    ax.bar_label(bars, padding=4)
    ax.set(title=name, xlabel='Outcome (q2 q1 q0)', ylabel='Count',
           ylim=(0, max(max(v) for v in runs.values()) * 1.23))
    ax.spines[['right', 'top']].set_visible(False)
fig.savefig('comparison.png', dpi=180)
plt.close(fig)
