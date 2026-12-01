import unittest
from app.calcul import addition, division

class TestCalcul(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(addition(2, 3), 5)

    def test_addition_negatifs(self):
        self.assertEqual(addition(-2, -3), -5)

    def test_division(self):
        self.assertEqual(division(8, 2), 4)

    def test_division_zero(self):
        with self.assertRaises(ValueError):
            division(5, 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
