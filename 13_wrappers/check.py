import unittest

from work import count_calls


class Challenge(unittest.TestCase):
    def test_example(self):
        def add(x, y=1):
            return x + y

        wrapped = count_calls(add)
        self.assertEqual(wrapped.calls, 0)
        self.assertEqual(wrapped(3, y=4), 7)
        self.assertEqual(wrapped.__name__, "add")
        self.assertEqual(wrapped.calls, 1)
        self.assertEqual(count_calls(add).calls, 0)

    def test_failure(self):
        wrapped = count_calls(int)
        with self.assertRaises(ValueError):
            wrapped("bad")
        self.assertEqual(wrapped.calls, 1)


if __name__ == "__main__":
    unittest.main()
