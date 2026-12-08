# Project ladder

Each project has a concrete result to explain. Use a local simulator unless a project explicitly needs hardware. Keep code, environment versions, plots or tables, and a short README together.

## 1. Single-qubit probabilities — beginner

Create a circuit that prepares |0⟩, applies an H gate, and measures 100, 1,000, and 10,000 shots. Predict the probability of each result first. Compare observed frequencies to 50/50 and explain sampling variation. Repeat with X before H. Start with [Qiskit quickstart](https://quantum.cloud.ibm.com/docs/en/guides/quick-start) or [Cirq Hello Qubit](https://quantumai.google/cirq/start/start).

**Deliverable:** code, expected probabilities, count table, and explanation.

## 2. Bell pair and teleportation — beginner

Prepare a Bell pair and measure both qubits. Show that 00 and 11 dominate while individual outcomes remain random. Then implement teleportation in simulation and compare the final state or measurement statistics with the input. Use [IBM basics](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information).

**Check:** explain why correlated classical bits alone do not prove entanglement.

## 3. Grover search on a tiny space — intermediate

Implement a marked-item oracle for a two- or three-qubit search space. Plot success probability against iteration count. Compare circuit construction and total wall-clock time with checking every item classically. Use [IBM computer science modules](https://quantum.cloud.ibm.com/learning/en/modules/computer-science).

**Check:** say how the oracle was built and count its cost. Do not claim a practical speedup from this toy case.

## 4. Noise sensitivity — intermediate

Run the same Bell or Grover circuit without noise and with at least two noise strengths. Change shot count separately. Use [Cirq noise models](https://quantumai.google/cirq/noise/representing_noise) or [Qiskit Aer](https://quantum.cloud.ibm.com/docs/en/qiskit/simulate-with-qiskit-aer).

**Deliverable:** plot of accuracy versus noise, model parameters, and an explanation of sampling error versus device noise.

## 5. Variational optimization — intermediate

Choose a small objective that can be checked classically, such as a two-qubit Hamiltonian. Optimize a parameterized circuit. Record initializations, optimizer calls, and final energy. Compare with exact diagonalization. Use [IBM variational design](https://quantum.cloud.ibm.com/learning/en/courses/variational-algorithm-design/index) or [PennyLane demonstrations](https://pennylane.ai/demonstrations/).

**Check:** show whether multiple random starts agree. Avoid general performance claims.

## 6. Quantum machine learning baseline — intermediate

Train a tiny parameterized-circuit classifier on a small public or synthetic dataset. Fix a train/test split. Compare with logistic regression or another simple classical baseline using the same data. Use [IBM QML](https://quantum.cloud.ibm.com/learning/en/courses/quantum-machine-learning/introduction).

**Deliverable:** metrics, data split, width and depth, shots, training budget, and variability across seeds.

## 7. Repetition-code decoder — advanced

Simulate a repetition code at several physical error probabilities. Decode syndromes, then plot logical error rate with confidence intervals. Start with [IBM error correction](https://quantum.cloud.ibm.com/learning/en/courses/foundations-of-quantum-error-correction/index); use [Stim](https://github.com/quantumlib/Stim/blob/main/README.md) and [PyMatching](https://github.com/oscarhiggott/PyMatching) for larger experiments.

**Check:** distinguish memory errors, measurement errors, and the assumptions of your decoder.

## 8. Resource estimate — advanced

Choose a specified algorithm and estimate logical qubits, physical qubits, and runtime under two hardware assumptions using the [Microsoft Resource Estimator](https://learn.microsoft.com/en-us/azure/quantum/quickstart-microsoft-resources-estimator). Record input program and all estimation parameters.

**Check:** explain which assumptions dominate. These are projections, not experimental measurements.

## Reproducible write-up template

1. **Question:** what are you testing?
2. **Prediction:** what should happen and why?
3. **Method:** code version, package versions, circuit, shots, backend, noise and optimizer settings.
4. **Results:** counts or metrics with units and uncertainty where relevant.
5. **Baseline:** comparable classical computation or exact answer.
6. **Limits:** what the result cannot establish and what you would test next.

