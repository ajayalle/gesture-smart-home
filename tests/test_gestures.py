import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from gestures import GestureController, COMMANDS

class TestGestures(unittest.TestCase):
    def test_activation_and_mapping(self):
        c = GestureController()
        self.assertIsNone(c.update(5, 0))
        self.assertIsNone(c.update(5, 2))
        self.assertEqual(c.update(5, 2.1), '1')
        for count in (0, 1, 2, 3, 4, 5):
            self.assertEqual(c.update(count, 3), COMMANDS[count])
        self.assertIsNone(c.update(5, 4))
    def test_interrupted_hold(self):
        c = GestureController()
        c.update(5, 0)
        c.update(None, 1)
        c.update(5, 3)
        self.assertIsNone(c.update(5, 4))
    def test_timeout_without_hand(self):
        c = GestureController()
        c.update(5, 0)
        c.update(5, 3)
        c.update(None, 13)
        self.assertFalse(c.active)
    def test_reactivation(self):
        c = GestureController()
        c.update(5, 0)
        c.update(5, 3)
        c.update(None, 14)
        c.update(5, 15)
        self.assertEqual(c.update(5, 18), '1')

if __name__ == '__main__':
    unittest.main()
