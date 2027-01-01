from storage import load_portfolio, save_trade, load_trades
from prices import get_price

TRADES = "trades.csv"

portfolio = load_portfolio(TRADES)


print("Welcome to the Portfolio Manager!")

while True:
    print()
    print("1. View portfolio")
    print("2. Buy")
    print("3. Sell")
    print("4. View trade history")
    print("5. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print(f"Cash: ${portfolio.cash:.2f}")
        print("Stocks:")
        for stock in portfolio.stocks.values():
            try:
                stock.price = get_price(stock.name)
            except ValueError as error:
                print(f"Using old price for {stock.name}: {error}")
            print(f"  {stock.name}: {stock.quantity} shares at ${stock.price:.2f} each, paid ${stock.avg_cost:.2f}, profit ${stock.profit():.2f}")
        print(f"Total value: ${portfolio.total_value():.2f}")
        print(f"Profit: ${portfolio.profit():.2f}")
        

    elif choice == "2":
        try:
            name = input("Stock name: ").strip().upper()
            price = get_price(name)
            print(f"{name} is ${price:.2f} a share")
            amount = int(input("Amount: "))
            print(f"Total: ${price * amount:.2f}")
            confirm = input("Confirm? y/n: ").strip().lower()
            if confirm == "y":
                portfolio.buy_stock(name, price, amount)
                save_trade(TRADES, "BUY", name, amount, price)
                print(f"Bought {amount} {name}")
            else:
                print("Purchase cancelled.")
        except (ValueError) as error:
            print(f"Couldn't buy: {error}")

    elif choice == "3":
        try:
            name = input("Stock name: ").strip().upper()
            price = get_price(name)
            print(f"{name} is ${price:.2f} a share")
            amount = int(input("Amount: "))
            print(f"Total: ${price * amount:.2f}")
            confirm = input("Confirm? y/n: ").strip().lower()
            if confirm == "y":
                portfolio.sell_stock(name, price, amount)
                save_trade(TRADES, "SELL", name, amount, price)
                print(f"Sold {amount} {name}")
            else:
                print("Sale cancelled.")
        except (ValueError) as error:
                print(f"Couldn't sell: {error}")

    elif choice == "4":
        print("Trade history:")
        for trade in load_trades(TRADES):
            print(f"{trade['time']}: {trade['side']} {trade['amount']} {trade['symbol']} at ${trade['price']}")
        if not load_trades(TRADES):
            print("No trades found.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")