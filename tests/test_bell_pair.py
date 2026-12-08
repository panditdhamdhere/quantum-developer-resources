import math
import unittest

from examples.bell_pair import bell_state, probabilities, sample_counts


class BellPairTests(unittest.TestCase):
    def test_state_and_probabilities(self):
        state = bell_state()
        self.assertEqual(state[1:3], [0j, 0j])
        self.assertAlmostEqual(state[0].real, 1 / math.sqrt(2))
        self.assertAlmostEqual(state[3].real, 1 / math.sqrt(2))
        for actual, expected in zip(probabilities(state), [0.5, 0, 0, 0.5]):
            self.assertAlmostEqual(actual, expected)

    def test_sampled_outcomes(self):
        counts = sample_counts(bell_state(), 1000, seed=7)
        self.assertEqual(sum(counts.values()), 1000)
        self.assertEqual(counts["01"], 0)
        self.assertEqual(counts["10"], 0)

    def test_invalid_shots(self):
        with self.assertRaises(ValueError):
            sample_counts(bell_state(), 0, seed=7)


if __name__ == "__main__":
    unittest.main()
