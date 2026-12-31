from stock import Stock

class Portfolio:
    def __init__(self, cash):
        self.cash = cash
        self.stocks = {}

    def buy_stock(self, name, price, amount):
        if amount <= 0 or price <= 0:
            raise ValueError("Amount and price must be positive")

        total_cost = price * amount
        if total_cost > self.cash:
            raise ValueError("Not enough cash to buy stock")

        if name in self.stocks:
            stock = self.stocks[name]
            stock.price = price
            stock.avg_cost = (stock.avg_cost * stock.quantity + price * amount) / (stock.quantity + amount)
        else:
            stock = Stock(name, price, 0)
            self.stocks[name] = stock

        stock.buy(amount)
        self.cash -= total_cost

    def sell_stock(self, name, price, amount):
        stock = self.stocks.get(name)
        if amount <= 0 or price <= 0:
            raise ValueError("Amount and price must be positive")
        if not stock:
            raise ValueError("Stock not in portfolio")
        stock.sell(amount)
        stock.price = price
        total_revenue = price * amount
        self.cash += total_revenue
        if stock.quantity == 0:
           del self.stocks[stock.name]

    def total_value(self):
        total_stock_value = sum(stock.value() for stock in self.stocks.values())
        return self.cash + total_stock_value

    def profit(self):
        return sum(stock.profit() for stock in self.stocks.values())