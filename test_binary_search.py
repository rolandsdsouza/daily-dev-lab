import unittest
from itertools import combinations_with_replacement

from binary_search import binary_search


class BinarySearchTests(unittest.TestCase):
    def test_empty(self):
        self.assertIsNone(binary_search([], 1))

    def test_boundaries(self):
        self.assertEqual(binary_search([-5, 0, 8], -5), 0)
        self.assertEqual(binary_search([-5, 0, 8], 8), 2)

    def test_first_duplicate(self):
        self.assertEqual(binary_search([2, 4, 4, 4, 9], 4), 1)

    def test_missing(self):
        for target in (1, 7, 10):
            with self.subTest(target=target):
                self.assertIsNone(binary_search([2, 4, 9], target))

    def test_against_linear_search(self):
        for size in range(7):
            for values in combinations_with_replacement(range(-2, 3), size):
                for target in range(-3, 4):
                    expected = values.index(target) if target in values else None
                    self.assertEqual(binary_search(values, target), expected,
                                     (values, target))


if __name__ == "__main__":
    unittest.main()
