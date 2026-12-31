import json
import csv
import os
from datetime import datetime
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
        return Portfolio(1000)  

def save_trade(filename, side, symbol, amount, price):
    is_new = not os.path.exists(filename)
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["time", "side", "symbol", "amount", "price"])
        time = datetime.now().isoformat(timespec="seconds")
        writer.writerow([time, side, symbol, amount, price])

