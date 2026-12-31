import yfinance as yf


def get_price(symbol):
    if not symbol:
        raise ValueError("Symbol cannot be empty")
    try:
        info = yf.Ticker(symbol).info
    except Exception:
        raise ValueError("Couldn't get the price, check your internet")

    price = info.get("regularMarketPrice")
    if price is None:
        raise ValueError("Stock not found")
    currency = info.get("currency")
    if currency != "USD":
        raise ValueError(f"Stock is not in USD, it is in {currency}")
    return price