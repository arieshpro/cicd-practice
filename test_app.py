import unittest
from app import add

class TestAddition(unittest.TestCase):

    def test_add_positive_numbers(self):
        self.assertEqual(add(10, 20), 30)

    def test_add_same_numbers(self):
        self.assertEqual(add(5, 5), 10)

    def test_add_zero(self):
        self.assertEqual(add(0, 0), 0)


if __name__ == "__main__":
    unittest.main()