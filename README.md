# 🚀 Binance Futures Trading Bot (Testnet)

## 📌 Overview

A command-line based trading bot built in Python that interacts with the Binance Futures Testnet API.
It supports MARKET, LIMIT, and STOP_MARKET orders with proper logging, validation, and modular architecture.

---

## ✨ Features

* Place MARKET, LIMIT, and STOP_MARKET orders
* Supports BUY and SELL operations
* CLI-based interaction using argparse
* Input validation and error handling
* Structured project design (client, orders, validators)
* Logging of API requests, responses, and errors

---

## 🛠️ Tech Stack

* Python 3.x
* python-binance
* argparse
* dotenv
* logging

---

## ⚙️ Setup Instructions

1. Clone the repository:

```
git clone <your-repo-link>
cd trading_bot
```

2. Create virtual environment:

```
python -m venv .venv
.venv\Scripts\activate   # Windows
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Create a `.env` file in root:

```
API_KEY=your_api_key
API_SECRET=your_secret_key
```

---

## 🚀 Usage

### ▶️ Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### ▶️ Limit Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 80000
```

### ▶️ Stop Market Order (Bonus)

```
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.002 --price 60000
```

---

## 📊 Sample Output

```
📊 Order Summary
------------------------------
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.002

🚀 Executing order...

✅ Order Result
------------------------------
Order ID       : 12345678
Status         : FILLED
Executed Qty   : 0.002
Avg Price      : 66234.12
```

---

## 📁 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── requirements.txt
├── trading.log
└── README.md
```

---

## 📜 Logging

All API requests, responses, and errors are logged in:

```
trading.log
```

---

## ⚠️ Notes

* This project uses Binance Futures **Testnet**
* Minimum order size (~100 USDT) applies
* Designed for demonstration and learning purposes

---

