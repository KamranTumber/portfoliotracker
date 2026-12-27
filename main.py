from storage import load_portfolio

loaded = load_portfolio("portfolio.json")
print(loaded.cash, loaded.stocks)