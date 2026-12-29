import unittest
from unittest.mock import Mock, call

from work import retry


class Challenge(unittest.TestCase):
    def test_example(self):
        wait = Mock()
        fetch = Mock(side_effect=[TimeoutError, TimeoutError, "ok"])
        self.assertEqual(retry(fetch, wait, 4), "ok")
        self.assertEqual(wait.call_args_list, [call(1), call(2)])

    def test_exhausted(self):
        wait = Mock()
        with self.assertRaises(TimeoutError):
            retry(Mock(side_effect=TimeoutError), wait, 6)
        self.assertEqual(wait.call_args_list, [call(x) for x in [1, 2, 4, 8, 8]])

    def test_fatal(self):
        wait = Mock()
        with self.assertRaises(ValueError):
            retry(Mock(side_effect=ValueError), wait, 3)
        wait.assert_not_called()
        with self.assertRaises(ValueError):
            retry(Mock(), wait, 0)


if __name__ == "__main__":
    unittest.main()
