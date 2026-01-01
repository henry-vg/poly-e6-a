import unittest

from inventory.stock import available


class StockTest(unittest.TestCase):
    def test_available_never_negative(self):
        self.assertEqual(available(5, 2), 3)
        self.assertEqual(available(1, 4), 0)
