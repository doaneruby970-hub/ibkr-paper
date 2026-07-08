# IBKR Paper Trading

A collection of Python automation scripts for Interactive Brokers paper trading using ib_insync.

## Features

- **TWS Connection Test** — Verify connectivity to the TWS paper trading API (port 7497) on the local machine; read account net liquidation value and server time
- **Market Order Placement** — Submit a market buy order for a specified US stock (default: AAPL) and monitor order status in real time until filled
- **Trading Monitor Bot** — A long-running automation script with the following capabilities:
  - Auto-detection of US Eastern trading hours (04:00–20:00 ET); weekends automatically enter standby
  - Auto-reconnect on disconnection
  - Daily trading status auto-reset
  - Real-time latest quote retrieval for the symbol
  - Extensible trading strategy framework (currently a demo logic that triggers a buy when the price crosses a threshold)

## Requirements

- Python 3.7+
- Interactive Brokers TWS (Trader Workstation) or IB Gateway installed and logged into a paper trading account
- Enable socket connections in TWS API settings and confirm the port is 7497

## Installation

```bash
git clone https://github.com/your-org/ibkr-paper.git
cd ibkr-paper
pip install ib_insync pytz
```

## Configuration

In TWS, complete the following settings (File → Global Configuration → API → Settings):

1. Check **Enable ActiveX and Socket Clients**
2. Confirm **Socket Port** is `7497` (paper trading default; live trading uses `7496`)
3. Check **Allow connections from localhost only** (recommended for security)
4. For debugging, optionally check **Include market data in API log**

The scripts do not require a `.env` file; all configuration is hardcoded directly in the scripts:
- Connection address: `127.0.0.1`
- Port: `7497`
- Symbol: `AAPL`
- Exchange route: `SMART`
- Currency: `USD`

To change the symbol or parameters, simply edit the corresponding variables in the script.

## Usage

**1. Connection Test**

Ensure TWS is running and logged into the paper trading account, then run:

```bash
python connect_test.py
```

On success, outputs the account net liquidation value (NetLiquidation) and current server time.

**2. Place a Market Order**

```bash
python place_order.py
```

Buys 1 share of AAPL at market price. Order status is printed to the console in real time (PendingSubmit → Submitted → Filled).

**3. Run the Monitor Bot**

```bash
python limit_order_test.py
```

Enters an infinite-loop monitoring mode. During trading hours, checks the price every 10 seconds; outside trading hours, outputs standby status every 5 seconds. Press `Ctrl+C` to stop.

## Notes

- All scripts connect to the paper trading port **7497**. For live trading, switch to port 7496 and test thoroughly before going live
- `clientId` is hardcoded to different values (0, 1, 2) in each script to avoid conflicts when running multiple scripts in the same TWS session
- Despite the filename "limit_order_test", the order placement logic in `limit_order_test.py` is currently commented out; the script is actually an extensible trading monitor framework. The strategy core is in the `execute_trade_logic()` function — replace that function to plug in your own strategy
- Running `limit_order_test.py` outside US Eastern trading hours will continuously output `💤 待机中` (standby) log messages; this is normal behavior
- This project does not include a `requirements.txt`; the only two third-party dependencies are `ib_insync` and `pytz`
