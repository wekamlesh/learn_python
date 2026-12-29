import unittest
from unittest.mock import Mock

from work import notify


class Challenge(unittest.TestCase):
    def test_example(self):
        send = Mock()
        self.assertIs(notify(send, " hi "), True)
        send.assert_called_once_with("hi")

    def test_blank(self):
        send = Mock()
        self.assertIs(notify(send, " "), False)
        send.assert_not_called()

    def test_failure(self):
        with self.assertRaises(TimeoutError):
            notify(Mock(side_effect=TimeoutError), "hi")


if __name__ == "__main__":
    unittest.main()
