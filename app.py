import streamlit as st

from circuits.superposition import superposition_demo
from circuits.entanglement import entanglement_demo
from circuits.grover import grover_demo
from circuits.quantum_rng import quantum_random_number
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quantum Visualizer", layout="centered")

st.title("⚛️ Quantum Algorithm Visualizer")

st.markdown("""
Explore fundamental quantum computing concepts interactively.

Select an option below to run a quantum experiment.
""")

# Sidebar menu
option = st.sidebar.selectbox(
    "Choose Experiment",
    ("Superposition", "Entanglement", "Grover Search", "Quantum RNG")
)

# Superposition
if option == "Superposition":

    st.header("Superposition")

    st.write("A qubit exists in both 0 and 1 states simultaneously.")
    st.markdown("""
### What is happening?

- The Hadamard gate creates superposition  
- The qubit exists in both |0⟩ and |1⟩  
- Measurement collapses it randomly  

This results in ~50% probability for each state.
""")

    if st.button("Run Superposition Demo"):

        st.write("Running...")
        qc,counts = superposition_demo()
        st.write("Result:", counts)
        
        fig = plot_histogram(counts)
        st.pyplot(fig)


# Entanglement
elif option == "Entanglement":

    st.header("Entanglement")

    st.write("Two qubits become correlated.")

    if st.button("Run Entanglement Demo"):

        

        qc,counts = entanglement_demo()
        st.write("Result:", counts)
        fig = plot_histogram(counts)
        st.pyplot(fig)


# Grover
elif option == "Grover Search":

    st.header("Grover's Algorithm")

    st.write("Quantum search with O(√N) complexity.")
    st.markdown("""
### Why Grover is powerful

Classical search: O(N)  
Quantum search: O(√N)

Example:

- N = 1,000,000  
- Classical → 1,000,000 steps  
- Quantum → 1,000 steps  
""")

    if st.button("Run Grover Demo"):

        st.write("Running...")

        qc,counts = grover_demo()
        st.write("Result:", counts)
        fig = plot_histogram(counts)
        st.pyplot(fig)


# RNG
elif option == "Quantum RNG":

    st.header("Quantum Random Number Generator")
    

    if st.button("Generate Random Number"):

        binary, number = quantum_random_number(4)
        st.success(f"Binary: {binary} → Decimal: {number}")


st.markdown("---")
st.markdown("Built using Qiskit + Streamlit | By Vijayalakshmi")
       