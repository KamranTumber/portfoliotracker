import json

from portfolio import Portfolio
from stock import Stock

def save_portfolio(portfolio, filename):
    data = {
        "cash": portfolio.cash,
        "stocks": {name: {"price": stock.price, "quantity": stock.quantity} for name, stock in portfolio.stocks.items()}
    }
    with open(filename, 'w') as f:
        json.dump(data, f)

def load_portfolio(filename):
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
        portfolio = Portfolio(data["cash"])
        for name, stock_data in data["stocks"].items():
            stock = Stock(name, stock_data["price"], stock_data["quantity"])
            portfolio.stocks[name] = stock
        return portfolio
    except FileNotFoundError:
        return Portfolio(1000)  # Start with $1000 if no saved portfolio exists

try:
    portfolio = load_portfolio("portfolio.json")
except FileNotFoundError:
    portfolio = Portfolio(1000)  # Start with $1000 if no saved portfolio exists