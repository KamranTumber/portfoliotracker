import json
import csv
import os
from datetime import datetime
from portfolio import Portfolio
from stock import Stock
STARTING_CASH = 10000

def save_portfolio(portfolio, filename):
    data = {
        "cash": portfolio.cash,
        "stocks": {name: {"price": stock.price, "quantity": stock.quantity} for name, stock in portfolio.stocks.items()}
    }
    with open(filename, 'w') as f:
        json.dump(data, f)

def load_portfolio(filename):
    portfolio = Portfolio(STARTING_CASH)
    try:
        with open(filename, newline="") as f:
            for row in csv.DictReader(f):
                symbol = row["symbol"]
                amount = int(row["amount"])
                price = float(row["price"])
                if row["side"] == "BUY":
                    portfolio.buy_stock(symbol, price, amount)
                else:
                    portfolio.sell_stock(symbol, price, amount)
    except FileNotFoundError:
            pass
    return portfolio 

def save_trade(filename, side, symbol, amount, price):
    is_new = not os.path.exists(filename)
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["time", "side", "symbol", "amount", "price"])
        time = datetime.now().isoformat(timespec="seconds")
        writer.writerow([time, side, symbol, amount, price])

def load_trades(filename):
    try:
        with open(filename, newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []
