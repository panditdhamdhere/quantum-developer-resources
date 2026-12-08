# Advanced developer tracks

Start these after you can create, simulate, and explain a small circuit. Each track suggests a concrete result to produce. Use simulators first; cloud hardware and GPU resources may require accounts or payment.

| Track | Learn from | Build and report |
| --- | --- | --- |
| Math refresh | [MIT OpenCourseWare linear algebra lectures](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/video_galleries/video-lectures/) | Derive the matrix and expected measurement probabilities for a one-qubit circuit. |
| Noise modeling | [Cirq: representing noise](https://quantumai.google/cirq/noise/representing_noise) | Compare ideal and noisy Bell-pair measurements across shot counts. State the noise model and parameters. |
| Error correction | [IBM foundations of quantum error correction](https://quantum.cloud.ibm.com/learning/en/courses/foundations-of-quantum-error-correction/index) and [Stim getting started](https://github.com/quantumlib/Stim/blob/main/README.md) | Simulate a repetition code under several error rates; plot logical versus physical error rates. |
| Hardware-aware workflows | [IBM Quantum tutorials](https://quantum.cloud.ibm.com/docs/en/tutorials) | Record transpiled circuit depth, two-qubit gate count, shot count, device, and observed results. |
| Hybrid programming | [NVIDIA CUDA-Q first program](https://nvidia.github.io/cuda-quantum/latest/using/basics/run_kernel.html) | Implement the same small circuit in Python and C++ (if available), then compare outputs. A GPU is optional. |
| Program formats | [OpenQASM 3 specification](https://openqasm.com/versions/3.0/intro.html) and [QIR specification](https://github.com/qir-alliance/qir-spec) | Export a circuit, inspect its operations, and document what was preserved or lost in conversion. |
| Resource estimation | [Microsoft resource estimator quickstart](https://learn.microsoft.com/en-us/azure/quantum/quickstart-microsoft-resources-estimator) | Estimate qubits and runtime under at least two explicit hardware assumptions. These are model estimates, not hardware benchmarks. |

Do not treat a smaller simulator runtime as evidence of quantum advantage. For performance work, compare equivalent tasks, include classical baselines, and disclose assumptions and hardware.
