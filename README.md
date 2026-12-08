# Quantum Developer Resources

A community-maintained starting point for people who want to **learn quantum computing by building things**. The [resource directory](RESOURCES.md) maps courses, SDKs, simulators, algorithms, noise, error correction, applications, and research sources. It is curated and open to additions; no list can include every resource on the internet.

**Jump to:** [First runnable example](examples/README.md) · [Resource directory](RESOURCES.md) · [Advanced tracks](ADVANCED.md) · [Project ideas](PROJECTS.md) · [Contributing](CONTRIBUTING.md)

## Start here

You need basic Python and a little linear algebra (vectors, matrices, complex numbers). You do **not** need access to quantum hardware: use a local simulator first.

1. **Learn the ideas.** Work through [IBM's Basics of Quantum Information](https://quantum.cloud.ibm.com/learning/en/courses) or the [PennyLane Codebook](https://pennylane.ai/codebook). Focus on states, gates, measurement, and entanglement.
2. **Build a circuit.** Run the [dependency-free Bell-pair example](examples/README.md), then follow [IBM's first quantum program](https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/build-and-run-your-first-quantum-program) or [Cirq's Hello Qubit](https://quantumai.google/cirq/start/start). Compare predicted probabilities with measured counts.
3. **Explain the result.** Create a Bell pair, measure it many times, and compare the observed counts with your prediction. Change a gate and explain what changed.
4. **Pick a track.** Use the paths below and the [resource directory](RESOURCES.md).

If you are starting from scratch, spend your first week on Python and linear algebra, then take one introductory course. In week two, run a circuit locally and explain its measurement counts. In week three, reproduce one result with a second simulator or an explicit noise model. Treat these as milestones, not a fixed schedule.

## Learning paths

| Path | Learn | Build | Next resource |
| --- | --- | --- | --- |
| Foundations | Qubits, gates, measurement, entanglement | Bell pair and teleportation simulation | [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en) |
| Algorithms | Oracles, amplitude amplification, Fourier transform | Small Grover search with a classical baseline | [IBM courses](https://quantum.cloud.ibm.com/learning/en/courses) |
| Hardware and noise | Shots, devices, noise, error mitigation | Compare ideal and noisy results; record assumptions | [IBM tutorials](https://quantum.cloud.ibm.com/docs/en/tutorials) |
| Quantum machine learning | Parameterized circuits and hybrid optimization | Tiny classifier against a classical baseline | [PennyLane demos](https://pennylane.ai/demonstrations/) |
| Physics and chemistry | Hamiltonians and time evolution | Simulate a two-level system | [QuTiP tutorials](https://qutip.org/qutip-tutorials/) |
| Error correction | Noise models, codes, fault tolerance | Implement a three-qubit bit-flip code in simulation | [IBM foundations course](https://quantum.cloud.ibm.com/learning/en/courses) |

**Keep expectations realistic:** small demonstrations help you learn, but they do not establish a practical speedup. Compare against a clear classical method and report device, shot count, noise, and runtime when making performance claims.

## Choose a tool

- **Qiskit:** circuits, IBM learning material, and IBM hardware workflows.
- **Cirq:** circuit construction and simulation, especially Google-oriented workflows.
- **PennyLane:** differentiable circuits, quantum machine learning, and chemistry examples.
- **Q#:** language-first quantum programming and resource estimation.
- **QuTiP:** open quantum systems and physics simulation.
- **Amazon Braket:** cloud access to simulators and multiple hardware providers; check AWS billing before use.

Links to official documentation and guided exercises are in [RESOURCES.md](RESOURCES.md). For noise, error correction, program formats, and resource estimation, use [advanced developer tracks](ADVANCED.md). Tool choice is a learning preference, not an endorsement.

## What to build next

Use [PROJECTS.md](PROJECTS.md) for progressively harder exercises with expected results, checks, and a short write-up template. Complete one project before adding another SDK. Record the version of each library you use because APIs change.

## Contribute

Found a broken link or a better resource? See [CONTRIBUTING.md](CONTRIBUTING.md). Please suggest resources that are accessible, maintained, and clear about prerequisites and costs. This repository links to external material; its original owners retain their own rights and terms.

## License

The original text and repository structure are licensed under [MIT](LICENSE). External linked content is **not** included in that license.
