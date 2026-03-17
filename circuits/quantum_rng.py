from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def quantum_random_number(bits=4):

    qc = QuantumCircuit(bits, bits)

    qc.h(range(bits))
    qc.measure(range(bits), range(bits))

    simulator = AerSimulator()

    result = simulator.run(qc, shots=1).result()

    counts = result.get_counts()

    binary = list(counts.keys())[0]

    number = int(binary, 2)

    return binary, number