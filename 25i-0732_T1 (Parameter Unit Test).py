import unittest
from data_utils import derive_params


class TestDeriveParams(unittest.TestCase):
    def test_handout_example(self):
        # Worked example: roll tails [732, 164, 1053] -> R = 1949
        params = derive_params(1949)
        self.assertEqual(params["R"], 1949)
        self.assertEqual(params["pair_no"], 49)
        self.assertEqual(params["pair_i"], 2)
        self.assertEqual(params["pair_j"], 15)
        self.assertEqual(params["n_random"], 47)
        self.assertEqual(params["attempt_factor"], 10)
        self.assertEqual(params["seed"], 1949)

    def test_zero_bounds(self):
        # R = 0 tests lower bounds of all mod formulas
        params = derive_params(0)
        self.assertEqual(params["pair_no"], 0)
        self.assertEqual((params["pair_i"], params["pair_j"]), (0, 1))
        self.assertEqual(params["n_random"], 20)
        self.assertEqual(params["attempt_factor"], 5)
        self.assertEqual(params["seed"], 0)

    def test_upper_bounds(self):
        # Pair 189 should be the final pair (18, 19)
        params = derive_params(189)
        self.assertEqual(params["pair_no"], 189)
        self.assertEqual((params["pair_i"], params["pair_j"]), (18, 19))


if __name__ == "__main__":
    unittest.main()