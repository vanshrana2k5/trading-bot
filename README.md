# Binance Futures Testnet Trading Bot

A Python CLI trading bot for placing orders on Binance USDT-M Futures Testnet.

## Setup

1. Install dependencies:
   pip install -r requirements.txt

2. Create a `.env` file in the project root:
   BINANCE_API_KEY=your_key_here
   BINANCE_API_SECRET=your_secret_here

## How to Run

**Market BUY:**
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

**Limit SELL:**
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 150000

**Help:**
python cli.py --help

## Assumptions

- All orders target Binance USDT-M Futures Testnet
- LIMIT orders default to GTC (Good Till Cancelled)
- Logs are saved daily to the `logs/` folder
- API keys must be from testnet.binancefuture.com