import unittest

from greet import greet


class TestGreet(unittest.TestCase):
    def test_greet_with_name(self):
        self.assertEqual(greet("Thomas"), "Hello, Thomas!")

    def test_greet_without_name(self):
        self.assertEqual(greet(""), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
