from portfolio import Portfolio

p = Portfolio(1000)
p.buy_stock("Apple", 200, 3)
p.buy_stock("Apple", 200, 1)
print(p.cash, p.stocks["Apple"].quantity, p.total_value())