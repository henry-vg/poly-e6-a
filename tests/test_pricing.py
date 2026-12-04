import unittest

from inventory.pricing import discounted


class PricingTest(unittest.TestCase):
    def test_discount_is_subtracted(self):
        self.assertEqual(discounted(10.0, 15), 8.5)
