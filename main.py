from storage import load_portfolio, save_portfolio

FILENAME = "portfolio.json"

portfolio = load_portfolio(FILENAME)
print("Welcome to the Portfolio Manager!")

while True:
    print()
    print("1. View portfolio")
    print("2. Buy")
    print("3. Sell")
    print("4. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print(f"Cash: ${portfolio.cash:.2f}")
        print("Stocks:")
        for stock in portfolio.stocks.values():
            print(f"  {stock.name}: {stock.quantity} shares at ${stock.price:.2f} each")
        print(f"Total value: ${portfolio.total_value():.2f}")
        print(f"Profit: ${portfolio.profit():.2f}")

    elif choice == "2":
        try:
            name = input("Stock name: ").strip().upper()
            price = float(input("Price: "))
            amount = int(input("Amount: "))
            portfolio.buy_stock(name, price, amount)
            save_portfolio(portfolio, FILENAME)
            print(f"Bought {amount} {name}")
        except ValueError as error:
            print(f"Couldn't buy: {error}")

    elif choice == "3":
        try:
            name = input("Stock name: ").strip().upper()
            price = float(input("Price: "))
            amount = int(input("Amount: "))
            portfolio.sell_stock(name, price, amount)
            save_portfolio(portfolio, FILENAME)
            print(f"Sold {amount} {name}")
        except ValueError as error:
            print(f"Couldn't sell: {error}")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")