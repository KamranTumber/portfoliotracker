from portfolio import Portfolio
import unittest

class TestPortfolio(unittest.TestCase):
    def test_buy_stock(self):
        portfolio = Portfolio(1000)
        portfolio.buy_stock("AAPL", 150, 2)
        assert portfolio.cash == 700
        assert portfolio.stocks["AAPL"].quantity == 2
        assert portfolio.stocks["AAPL"].price == 150

    def test_sell_stock(self):
        portfolio = Portfolio(1000)
        portfolio.buy_stock("AAPL", 150, 2)
        portfolio.sell_stock("AAPL", 160, 1)
        assert portfolio.cash == 860
        assert portfolio.stocks["AAPL"].quantity == 1
        assert portfolio.stocks["AAPL"].price == 160

    def test_total_value(self):
        portfolio = Portfolio(1000)
        portfolio.buy_stock("AAPL", 150, 2)
        assert portfolio.total_value() == 1000

    def test_profit(self):
        portfolio = Portfolio(1000)
        portfolio.buy_stock("AAPL", 110, 2)
        portfolio.sell_stock("AAPL", 160, 1)
        assert portfolio.profit() == 50

    def test_average_cost(self):
        portfolio = Portfolio(1000)
        portfolio.buy_stock("AAPL", 100, 2)
        portfolio.buy_stock("AAPL", 130, 1)
        assert portfolio.stocks["AAPL"].avg_cost == 110
        assert portfolio.profit() == 60
