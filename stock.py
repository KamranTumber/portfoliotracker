class Stock:
    def __init__(self, name, price, quantity):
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
            raise ValueError("Not enough stock to sell")
        self.quantity -= amount

apple = Stock("Apple", 150, 10)
