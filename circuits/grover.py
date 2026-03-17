from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def grover_demo():

    qc = QuantumCircuit(2, 2)

    # Step 1: create superposition
    qc.h([0, 1])

    # Step 2: oracle (mark the solution)
    qc.cz(0, 1)

    # Step 3: diffusion operator
    qc.h([0, 1])
    qc.x([0, 1])
    qc.h(1)
    qc.cx(0, 1)
    qc.h(1)
    qc.x([0, 1])
    qc.h([0, 1])

    # Step 4: measurement
    qc.measure([0, 1], [0, 1])

    simulator = AerSimulator()

    result = simulator.run(qc, shots=1000).result()

    counts = result.get_counts()

    #print(counts)

    #plot_histogram(counts)
    #plt.show()
    return qc,counts

