import unittest
from stock import Stock

class TestStock(unittest.TestCase):
    def test_value(self):
        apple = Stock("Apple", 200, 5)            # make
        result = apple.value()                    # do
        self.assertEqual(result, 1000)            # check

    def test_buy(self):
        apple = Stock("Apple", 200, 5)
        apple.buy(3)
        self.assertEqual(apple.quantity, 8)

    def test_sell(self):
        apple = Stock("Apple", 200, 5)
        apple.sell(2)
        self.assertEqual(apple.quantity, 3)

    def test_sell_more_than_owned(self):
        apple = Stock("Apple", 200, 5)
        with self.assertRaises(ValueError):
            apple.sell(6)