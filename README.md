# Binance Futures Testnet Trading Bot

A Python CLI application to place orders on Binance USDT-M Futures Testnet with structured logging and error handling.

## Project Structure

```
trading_bot/
  bot/
    __init__.py          # Package exports
    client.py            # Binance REST API client with HMAC signing
    orders.py            # Order placement logic
    validators.py        # Input validation
    logging_config.py    # Logging setup
  logs/                  # Auto-generated log files
  cli.py                 # CLI entry point (Typer)
  requirements.txt
  README.md
```

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/vanshrana2k5/trading-bot.git
cd trading-bot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file in the project root
```
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```
Get your API keys from: https://testnet.binancefuture.com

## How to Run

### Market BUY order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Market SELL order
```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.01
```

### Limit BUY order
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 80000
```

### Limit SELL order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 150000
```

### View all options
```bash
python cli.py --help
```

## Sample Output

```
Order Request:
  Symbol    BTCUSDT
  Side      BUY
  Type      MARKET
  Quantity  0.01

Order Response:
  Order ID      13120462122
  Status        NEW
  Executed Qty  0.0000
  Avg Price     0.00

✓ Order placed successfully!
```

## Logging

- Logs saved daily to `logs/trading_bot_YYYYMMDD.log`
- Each entry includes timestamp, level, and message
- API requests and responses are both logged
- Errors logged with full Binance error codes

## Assumptions

- All orders target Binance USDT-M Futures Testnet only
- LIMIT orders use GTC (Good Till Cancelled) by default
- API keys must be from testnet.binancefuture.com (not real Binance)
- Price is required for LIMIT orders, optional for MARKET orders

## Error Handling

- Invalid symbol, side, or order type → clear validation message
- Missing price for LIMIT order → descriptive error
- API errors → logged and displayed with Binance error code
- Network failures → caught and reported cleanly