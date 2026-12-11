import unittest
import pearson as m

class T(unittest.TestCase):
    def test_line(self):
        self.assertAlmostEqual(m.pearson([1.0, 2.0, 3.0], [3.0, 5.0, 7.0]), 1.0)

    def test_flat(self):
        with self.assertRaises(ValueError):
            m.pearson([1.0, 1.0, 1.0], [1.0, 2.0, 3.0])


    def test_spearman(self):
        self.assertAlmostEqual(m.spearman([1.0, 2.0, 3.0], [3.0, 5.0, 7.0]), 1.0)

if __name__ == "__main__":
    unittest.main()
