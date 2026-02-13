# Simplified Trading Bot – Binance Futures Testnet (USDT-M)

## Overview

This project is a simplified trading bot built using Python 3.x that places orders on Binance Futures Testnet (USDT-M).

The application follows a clean, modular architecture with:

- Separate API and CLI layers
- Input validation
- Structured logging
- Proper error handling
- REST-based Testnet integration
- Simulation mode (when API keys are not provided)

The bot supports both **MARKET** and **LIMIT** orders for **BUY** and **SELL** sides.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- Support BUY and SELL
- Command Line Interface (argparse)
- Structured logging to file
- Exception handling
- REST API implementation (no external Binance SDK)
- Simulation (dry-run) mode if API keys are not configured

---

## Project Structure

trading_bot/

│
├── bot/
│ ├── init.py
│ ├── client.py # Binance Futures REST client wrapper
│ ├── orders.py # Order placement logic
│ ├── validators.py # CLI input validation
│ ├── logging_config.py # Logging configuration
│
├── cli.py # CLI entry point
├── .env # API credentials (optional)
├── requirements.txt
├── trading_bot.log
└── README.md

Setup Instructions
1. Clone or Download Repository
git clone: https://github.com/nitin-yadav25/binance-futures-trading-bot.git
cd trading_bot


If using a ZIP file, extract it and open the project folder.

2. Create Virtual Environment
python -m venv venv


Activate on Windows PowerShell:

.\venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt


Dependencies used:

requests

python-dotenv

Base URL used for all API interactions:

https://testnet.binancefuture.com


If API credentials are not provided, the bot automatically runs in simulation mode.

Usage Examples
Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000

Sample Output (Simulation Mode)
===== ORDER SUMMARY =====
Order ID      : 123456789
Symbol        : BTCUSDT
Side          : BUY
Type          : MARKET
Status        : FILLED
Executed Qty  : 0.001
Mode          : Simulated order (API keys not provided)
=========================

Logging

All requests, responses, and errors are logged to:

trading_bot.log


Log entries include:

Timestamp

Log level

Action details

Error messages (if any)

Author

Nitin Kumar
Python Developer
