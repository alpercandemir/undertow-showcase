import unittest

from payment import calculate_fee


class PaymentTests(unittest.TestCase):
    def test_small_payment_has_a_fee(self):
        self.assertEqual(calculate_fee(99), 5)

    def test_large_payment_has_no_fee(self):
        self.assertEqual(calculate_fee(101), 0)
