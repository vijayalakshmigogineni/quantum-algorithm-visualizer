from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def superposition_demo():

    qc = QuantumCircuit(1,1)

    qc.h(0)
    qc.measure(0,0)

    simulator = AerSimulator()

    result = simulator.run(qc, shots=1000).result()

    counts = result.get_counts()

    #print(counts)

    #plot_histogram(counts)
    #plt.show()
    return qc,counts

