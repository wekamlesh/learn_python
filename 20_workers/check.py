import unittest
import threading

from work import process


class Challenge(unittest.TestCase):
    def test_example(self):
        gate = threading.Barrier(2, timeout=3)

        def worker(value):
            gate.wait()
            return value * 2

        self.assertEqual(process([3, 1, 2, 4], worker, 2), [6, 2, 4, 8])

    def test_error(self):
        with self.assertRaises(ValueError):
            process([], abs, 0)
        with self.assertRaises(ZeroDivisionError):
            process([0], lambda x: 1 / x, 1)
        self.assertEqual(process([], abs, 1), [])


if __name__ == "__main__":
    unittest.main()
