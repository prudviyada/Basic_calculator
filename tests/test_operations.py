"""Tests for the calculator's arithmetic operations.

These use the standard library's ``unittest`` so they run with no extra
installs (``python -m unittest``) and also work under ``pytest``.
"""

import unittest

from calculator import operations


class TestOperations(unittest.TestCase):
    def test_add(self):
        self.assertEqual(operations.add(2, 3), 5)
        self.assertEqual(operations.add(-1, 1), 0)
        self.assertAlmostEqual(operations.add(2.5, 0.5), 3.0)

    def test_subtract(self):
        self.assertEqual(operations.subtract(10, 4), 6)
        self.assertEqual(operations.subtract(0, 5), -5)

    def test_multiply(self):
        self.assertEqual(operations.multiply(3, 4), 12)
        self.assertEqual(operations.multiply(-2, 5), -10)
        self.assertEqual(operations.multiply(7, 0), 0)

    def test_divide(self):
        self.assertEqual(operations.divide(10, 2), 5)
        self.assertAlmostEqual(operations.divide(7, 2), 3.5)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            operations.divide(1, 0)

    def test_power(self):
        self.assertEqual(operations.power(2, 10), 1024)
        self.assertEqual(operations.power(9, 0), 1)
        self.assertAlmostEqual(operations.power(4, 0.5), 2.0)

    def test_modulo(self):
        self.assertEqual(operations.modulo(10, 3), 1)
        self.assertEqual(operations.modulo(8, 4), 0)

    def test_modulo_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            operations.modulo(5, 0)


if __name__ == "__main__":
    unittest.main()
