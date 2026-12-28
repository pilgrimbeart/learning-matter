import unittest
import numpy as np
from medium import Sheet
from study import measure


class SheetTests(unittest.TestCase):
    def test_quiet(self):
        s = Sheet()
        for _ in range(10):
            fired, incoming = s.step()
            self.assertFalse(fired.any() or incoming.any())

    def test_matched_trials(self):
        row, cases = measure(11, .005)
        self.assertTrue(.6 < row['centre_delay'] < 1)
        self.assertLess(abs(row['flank_delay']), .1)
        self.assertEqual(row['min_reach'], 81**2)
        self.assertEqual((row['probe_min'], row['probe_max']), (1, 1))
        self.assertTrue(.95 < row['light_ratio'] < 1.05)
        np.testing.assert_array_equal(cases['left']['arrival'][:, :20],
                                      cases['disc']['arrival'][:, :20])


if __name__ == '__main__':
    unittest.main()
