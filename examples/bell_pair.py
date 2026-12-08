"""Prepare and sample a Bell pair with only the Python standard library.

Qubit 0 is the left bit in the printed basis labels: |q0 q1>.
This is an ideal two-qubit state-vector example, not a hardware simulation.
"""

import argparse
import math
import random


def bell_state():
    """Apply H to q0, then CNOT(q0, q1), starting from |00>."""
    state = [1 + 0j, 0j, 0j, 0j]
    # H on q0 mixes |00> with |10>.
    state[0], state[2] = (state[0] + state[2]) / math.sqrt(2), (state[0] - state[2]) / math.sqrt(2)
    # CNOT swaps |10> and |11> when q0 is 1.
    state[2], state[3] = state[3], state[2]
    return state


def probabilities(state):
    return [abs(amplitude) ** 2 for amplitude in state]


def sample_counts(state, shots, seed):
    if shots < 1:
        raise ValueError("shots must be positive")
    labels = ("00", "01", "10", "11")
    draws = random.Random(seed).choices(labels, weights=probabilities(state), k=shots)
    return {label: draws.count(label) for label in labels}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shots", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    if args.shots < 1:
        parser.error("--shots must be positive")

    state = bell_state()
    print("Basis:         |00>   |01>   |10>   |11>")
    print("Probabilities:", " ".join(f"{p:.3f}" for p in probabilities(state)))
    print(f"Counts ({args.shots} shots, seed {args.seed}):", sample_counts(state, args.shots, args.seed))
    print("Expected: approximately half 00 and half 11; never 01 or 10.")


if __name__ == "__main__":
    main()
