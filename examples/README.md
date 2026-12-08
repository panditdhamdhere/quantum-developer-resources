# Bell pair: your first reproducible quantum example

This example uses only Python's standard library. It models an **ideal two-qubit state vector**: no device noise, SDK, account, or cloud access.

## Run it

From the repository root:

~~~sh
python3 examples/bell_pair.py
python3 examples/bell_pair.py --shots 10000 --seed 7
~~~

The script starts in |00⟩, applies a Hadamard gate to qubit 0, then a controlled-NOT with qubit 0 controlling qubit 1. The resulting state is (|00⟩ + |11⟩)/√2. It prints exact probabilities followed by sampled counts. With 1,000 shots, expect roughly 500 each of 00 and 11; 01 and 10 have zero probability.

A fixed seed makes the counts reproducible. Changing the seed changes the sample, not the predicted probabilities. More shots generally make the observed fractions closer to 50/50.

## What to check

1. Why does the H gate create two nonzero amplitudes?
2. Which amplitude does CNOT move?
3. Why do 00 and 11 occur, but not 01 and 10?
4. Why can one qubit's measurement still be random?
5. Why do correlated measurement counts alone not prove entanglement?

For an SDK version with circuit diagrams and simulator tools, continue with [Qiskit quickstart](https://quantum.cloud.ibm.com/docs/en/guides/quick-start) or [Cirq Hello Qubit](https://quantumai.google/cirq/start/start). Compare their ideal probabilities with this script.

## Verify

~~~sh
python3 -m unittest discover -s tests
~~~

