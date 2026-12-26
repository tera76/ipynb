from math import floor, pi, sqrt

from qiskit import QuantumCircuit
from qiskit.circuit.library import ZGate
from qiskit_aer import AerSimulator


def oracle(target: str) -> QuantumCircuit:
    """Build an oracle that marks the computational-basis state target."""
    if not target or set(target) - {"0", "1"}:
        raise ValueError("target deve essere una stringa binaria non vuota")

    n = len(target)
    qc = QuantumCircuit(n)

    if n == 1:
        if target == "0":
            qc.z(0)
        else:
            qc.x(0)
            qc.z(0)
            qc.x(0)
        return qc

    for index, bit in enumerate(target):
        if bit == "0":
            qc.x(index)

    qc.append(ZGate().control(n - 1), range(n))

    for index, bit in enumerate(target):
        if bit == "0":
            qc.x(index)
    return qc


def diffuser(n: int) -> QuantumCircuit:
    """Apply inversion about the average."""
    qc = QuantumCircuit(n)
    qc.h(range(n))
    qc.x(range(n))
    qc.h(n - 1)
    if n == 1:
        qc.z(0)
    else:
        qc.mcx(list(range(n - 1)), n - 1)
    qc.h(n - 1)
    qc.x(range(n))
    qc.h(range(n))
    return qc


def grover_circuit(target: str, iterations: int | None = None) -> QuantumCircuit:
    """Create a Grover circuit that searches for target."""
    n = len(target)
    if iterations is None:
        iterations = max(1, floor(pi / 4 * sqrt(2**n)))

    qc = QuantumCircuit(n, n)
    qc.h(range(n))
    for _ in range(iterations):
        qc.compose(oracle(target), inplace=True)
        qc.compose(diffuser(n), inplace=True)
    qc.measure(range(n), range(n))
    return qc


def run_grover(target: str, iterations: int | None = None, shots: int = 1000):
    """Execute the circuit on AerSimulator and return counts plus iterations."""
    circuit = grover_circuit(target, iterations)
    if iterations is None:
        iterations = max(1, floor(pi / 4 * sqrt(2 ** len(target))))
    counts = AerSimulator().run(circuit, shots=shots).result().get_counts()
    return counts, iterations
