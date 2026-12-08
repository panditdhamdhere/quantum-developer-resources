# Quantum developer resource directory

Last reviewed: 2026-12-08. This is a curated map of original sources, not every resource on the internet. Start with one course and one SDK. Links and access terms can change. “Free reading” describes the linked material, not cloud compute or hardware.

## Contents

- [Prerequisites](#prerequisites)
- [Courses and exercises](#courses-and-exercises)
- [SDKs and simulators](#sdks-and-simulators)
- [Algorithms and theory](#algorithms-and-theory)
- [Hardware and noise](#hardware-and-noise)
- [Error correction](#error-correction)
- [Machine learning](#machine-learning)
- [Physics and chemistry](#physics-and-chemistry)
- [Languages and interoperability](#languages-and-interoperability)
- [Cloud and resource estimation](#cloud-and-resource-estimation)
- [Research and community](#research-and-community)

**Levels:** B = beginner, I = intermediate, A = advanced. **Access:** Reading = public learning material; Account = sign-in may be needed to save progress; Cloud = account, charges, or access restrictions may apply. Check current terms before launching jobs.

## Prerequisites

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [Python tutorial](https://docs.python.org/3/tutorial/) | B / Reading | Functions, loops, modules, and scripts before choosing a Python SDK. |
| [MIT OCW: Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/video_galleries/video-lectures/) | B / Reading | Vectors, matrices, eigenvalues, and transformations. |
| [MIT OCW: Quantum Physics I](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/) | I / Reading | Physical foundations; more mathematical than a programming course. |
| [Quantum Country](https://quantum.country/qcvc) | B / Reading | Intuition with spaced-repetition questions. |

## Courses and exercises

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en) | B–A / Reading | Course and module index. |
| [IBM: Basics of Quantum Information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information) | B / Reading | States, circuits, entanglement, and measurement in sequence. |
| [IBM: First quantum program](https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/build-and-run-your-first-quantum-program) | B / Reading; Cloud optional | Build an entangled circuit and inspect output. |
| [PennyLane Codebook](https://pennylane.ai/codebook) | B–A / Reading; Account for progress may apply | Short coding challenges. |
| [PennyLane learning paths](https://pennylane.ai/codebook/learning-paths) | B–A / Reading; Account for progress may apply | Ordered paths through foundations and applications. |
| [Cirq: Hello Qubit](https://quantumai.google/cirq/start/start) | B / Reading | First circuit and measurements in Python. |
| [Microsoft: First Q# program](https://learn.microsoft.com/en-us/training/modules/qsharp-create-first-quantum-development-kit/) | B / Reading | Build a small Q# program. |
| [Microsoft Quantum Katas](https://github.com/microsoft/QuantumKatas) | B–I / Reading | Exercises with tests; consult the repository for the current setup. |

## SDKs and simulators

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [Qiskit guides](https://quantum.cloud.ibm.com/docs/en/guides) | B–A / Reading | Current APIs, circuits, and execution. |
| [Qiskit quickstart](https://quantum.cloud.ibm.com/docs/en/guides/quick-start) | B / Reading | Minimal runnable circuit. |
| [Qiskit tutorials](https://quantum.cloud.ibm.com/docs/en/tutorials) | I / Reading; Cloud optional | End-to-end workflows. |
| [Qiskit Aer simulation](https://quantum.cloud.ibm.com/docs/en/qiskit/simulate-with-qiskit-aer) | I / Reading | Exact and shot-based noisy simulation. |
| [Cirq basics](https://quantumai.google/cirq/start/basics) | I / Reading | Gates, moments, circuits, and simulation. |
| [Cirq installation](https://quantumai.google/cirq/start/install) | B / Reading | Current supported Python and install steps. |
| [PennyLane demonstrations](https://pennylane.ai/demonstrations/) | I–A / Reading | Runnable algorithms, chemistry, and ML examples. |
| [QuTiP documentation](https://qutip.org/docs/latest/) | I–A / Reading | States, operators, solvers, and open systems. |
| [QuTiP tutorials](https://qutip.org/qutip-tutorials/) | I–A / Reading | Notebook examples for dynamics and control. |
| [NVIDIA CUDA-Q: first kernel](https://nvidia.github.io/cuda-quantum/latest/using/basics/run_kernel.html) | I / Reading | Python or C++ kernels; GPU optional for the basic example. |

## Algorithms and theory

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [IBM computer science modules](https://quantum.cloud.ibm.com/learning/en/modules/computer-science) | I / Reading | Teleportation, Grover search, QFT, and other guided topics. |
| [IBM course catalog](https://quantum.cloud.ibm.com/learning/en/courses) | B–A / Reading | Find current algorithm courses. |
| [Caltech Quantum Computation course](https://preskill.caltech.edu/ph219/ph219_2026.html) | A / Reading | Deeper lecture material and theory. |
| [OpenQASM 3 specification](https://openqasm.com/versions/3.0/intro.html) | A / Reading | Precise program and classical-control semantics. |

## Hardware and noise

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [Cirq: representing noise](https://quantumai.google/cirq/noise/representing_noise) | I / Reading | Build channels and compare with ideal output. |
| [Cirq Quantum Virtual Machine](https://quantumai.google/cirq/simulate/quantum_virtual_machine) | A / Reading | Device-like simulation and calibration data. |
| [IBM local simulators](https://quantum.cloud.ibm.com/docs/en/guides/local-simulators) | I / Reading | Choose local simulation before remote hardware. |
| [IBM tutorials](https://quantum.cloud.ibm.com/docs/en/tutorials) | I–A / Reading; Cloud optional | Transpilation, execution, and mitigation workflows. |
| [Braket simulator comparison](https://docs.aws.amazon.com/braket/latest/developerguide/choose-a-simulator.html) | I / Reading; Cloud for jobs | Match simulator to task and limits. |

For a benchmark, record circuit, shots, device or simulator, noise model, transpilation settings, runtime definition, and a comparable classical baseline. A small demonstration does not establish quantum advantage.

## Error correction

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [IBM: Foundations of Quantum Error Correction](https://quantum.cloud.ibm.com/learning/en/courses/foundations-of-quantum-error-correction/index) | I–A / Reading | Codes, syndrome measurements, and fault tolerance. |
| [Stim](https://github.com/quantumlib/Stim/blob/main/README.md) | A / Reading | Stabilizer simulation and detector error models. |
| [PyMatching](https://github.com/oscarhiggott/PyMatching) | A / Reading | Decode syndrome data with minimum-weight matching. |
| [Microsoft Resource Estimator](https://learn.microsoft.com/en-us/azure/quantum/quickstart-microsoft-resources-estimator) | A / Reading | Estimate resources under explicit assumptions. |

## Machine learning

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [IBM: Quantum Machine Learning](https://quantum.cloud.ibm.com/learning/en/courses/quantum-machine-learning/introduction) | I / Reading | Core concepts and limits of QML. |
| [PennyLane demonstrations](https://pennylane.ai/demonstrations/) | I–A / Reading | Variational circuits, gradients, and hybrid examples. |
| [IBM: Variational Algorithm Design](https://quantum.cloud.ibm.com/learning/en/courses/variational-algorithm-design/index) | I–A / Reading | Ansatz design, optimization, and evaluation. |

Compare a QML model with a simple classical model on the same data split. Report width, depth, shots, optimizer budget, and uncertainty.

## Physics and chemistry

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [QuTiP tutorials](https://qutip.org/qutip-tutorials/) | I–A / Reading | Time evolution and open-system models. |
| [OpenFermion](https://github.com/quantumlib/OpenFermion) | A / Reading | Fermionic operators and electronic structure. |
| [IBM: Quantum Chemistry with VQE](https://quantum.cloud.ibm.com/learning/en/courses/quantum-chem-with-vqe) | I–A / Reading | Map a small chemistry problem to VQE. |
| [MIT Quantum Physics I](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/) | I / Reading | Physical interpretation and mathematical background. |

## Languages and interoperability

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [OpenQASM 3](https://openqasm.com/versions/3.0/intro.html) | A / Reading | Circuit interchange and classical control. |
| [QIR specification](https://github.com/qir-alliance/qir-spec) | A / Reading | LLVM-based quantum intermediate representation. |
| [Q# first program](https://learn.microsoft.com/en-us/training/modules/qsharp-create-first-quantum-development-kit/) | B / Reading | Language-first quantum programming. |
| [CUDA-Q](https://nvidia.github.io/cuda-quantum/latest/using/basics/run_kernel.html) | I / Reading | Hybrid quantum-classical kernels. |

## Cloud and resource estimation

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [IBM Quantum documentation](https://quantum.cloud.ibm.com/docs/en/guides) | I / Reading; Cloud for hardware | Account, execution, and device workflows. |
| [Amazon Braket getting started](https://docs.aws.amazon.com/braket/latest/developerguide/braket-get-started.html) | I / Reading; Cloud for jobs | AWS setup before creating tasks. |
| [Amazon Braket cost tracking](https://docs.aws.amazon.com/braket/latest/developerguide/braket-pricing.html) | I / Reading | Check billing guidance before jobs. |
| [Microsoft hybrid computing concepts](https://learn.microsoft.com/en-us/azure/quantum/hybrid-computing-concepts) | I / Reading | Classical and quantum control models. |
| [Microsoft Resource Estimator](https://learn.microsoft.com/en-us/azure/quantum/quickstart-microsoft-resources-estimator) | A / Reading | Estimates, not hardware benchmarks. |

## Research and community

| Resource | Level / access | Use it for |
| --- | --- | --- |
| [Quantum journal](https://quantum-journal.org/) | I–A / Reading | Peer-reviewed open quantum-science papers. |
| [arXiv quantum physics archive](https://arxiv.org/archive/quant-ph) | I–A / Reading | Preprints; posting alone is not peer review. |
| [Quantum Computing Stack Exchange](https://quantumcomputing.stackexchange.com/) | B–A / Reading; Account to post | Search focused questions and ask reproducible ones. |
| [Qiskit GitHub organization](https://github.com/Qiskit) | I–A / Reading; Account to contribute | Source code, issues, and contribution opportunities. |
| [Cirq GitHub repository](https://github.com/quantumlib/Cirq) | I–A / Reading; Account to contribute | Implementation and issue discussions. |

## Keeping this useful

Entries need a clear learning outcome, canonical URL, and honest access note. Vendor sources explain their own tools; they are not independent comparisons. Broken links and changed access terms are expected. [Suggest a correction](CONTRIBUTING.md) with a checked date, prerequisites, and access conditions.

