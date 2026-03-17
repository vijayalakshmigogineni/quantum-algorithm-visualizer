from circuits.superposition import superposition_demo
from circuits.entanglement import entanglement_demo
from circuits.grover import grover_demo
from circuits.quantum_rng import quantum_random_number

def run_superposition():

    print("\n--- Superposition Demo ---")

    superposition_demo()


def run_entanglement():

    print("\n--- Entanglement Demo ---")

    entanglement_demo()


def run_grover():

    print("\n--- Grover Search Demo ---")

    grover_demo()


def run_quantum_rng():

    print("\n--- Quantum Random Number Generator ---")

    for i in range(5):
        bit = quantum_random_number()
        print(f"Run {i+1}: {bit}")



def main():

    print("\n===== Quantum Algorithm Visualizer =====\n")

    run_superposition()

    run_entanglement()

    run_grover()

    run_quantum_rng()


if __name__ == "__main__":

    main()