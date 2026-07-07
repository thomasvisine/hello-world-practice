import unittest

from greet import greet, shout


class TestGreet(unittest.TestCase):
    def test_greet_with_name(self):
        self.assertEqual(greet("Thomas"), "Hello, Thomas!")

    def test_greet_without_name(self):
        self.assertEqual(greet(""), "Hello, world!")


class TestShout(unittest.TestCase):
    def test_shout_with_name(self):
        self.assertEqual(shout("Thomas"), "HELLO, THOMAS!")


if __name__ == "__main__":
    unittest.main()
