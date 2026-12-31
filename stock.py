class Stock:
    def __init__(self, name, price, quantity):
        self.avg_cost = price
        self.name = name
        self.price = price
        self.quantity = quantity

    def value(self):
        return self.price * self.quantity

    def buy(self, amount):
        if amount <= 0:
            raise ValueError("Invalid buy amount")
        self.quantity += amount

    def sell(self, amount):
        if amount <= 0 or amount > self.quantity:
            raise ValueError("Invalid sell amount")
        self.quantity -= amount

    def profit(self):
        return (self.price - self.avg_cost) * self.quantity


