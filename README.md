# Paper Trading app

A Python app that runs in the terminal and lets you buy and sell shares with "paper" money (fake money).
Formerly known as portfolio tracker, now a paper trading app that utilises yfinance to let users trade in real time 
## Progress

Renamed, Recoded and Rebranded under github.com/kamrantumber/paper_trade_app
formerly portfoliotracker.
now updated to not trade pretend stocks and instead be able to trade NASDAQ/NYSE and other USD exchanges in real time.

## How to run

You need Python 3 and an internet connection for live prices. You don't need an API key.

```
git clone https://github.com/kamrantumber/paper_trade_app.git
cd paper_trade_app
pip install -r requirements.txt
python main.py
```

You start with $10,000 of pretend money. Your trades are saved in `trades.csv`, so delete that file if you want to start again.

To run the tests:

```
python -m unittest
```

## License

GNU General Public License v3.0. See [LICENSE](LICENSE).
