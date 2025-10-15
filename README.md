# Real-time Breakout Detection with Kite Connect and Telegram

This Python script connects to the Kite WebSocket to track real-time stock prices, checks for breakout conditions, and sends notifications to a Telegram channel.

## Features

- Real-time price tracking using Kite Connect WebSocket.
- Pluggable breakout conditions.
- Telegram notifications for buy/sell signals.
- Easy to configure and use.

## Prerequisites

- Python 3.6+
- A Zerodha Kite developer account with an API key.
- A Telegram account and a bot token.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/kite-breakout-bot.git
   cd kite-breakout-bot
   ```

2. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. **`config.py`:**
   Open the `config.py` file and replace the placeholder values with your actual credentials.

   ```python
   # config.py

   # Kite Connect API credentials
   KITE_API_KEY = "YOUR_API_KEY"
   KITE_ACCESS_TOKEN = "YOUR_ACCESS_TOKEN"

   # Telegram Bot credentials
   TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
   TELEGRAM_CHAT_ID = "YOUR_TELEGRAM_CHAT_ID"
   ```

2. **`breakouts.py`:**
   Open the `breakouts.py` file to define your breakout conditions. You can add, remove, or modify the conditions in the `breakout_conditions` list.

   ```python
   # breakouts.py

   breakout_conditions = [
       {
           'instrument_token': 256265,  # Example: RELIANCE on NSE
           'buy_price': 2500.0,
           'sell_price': 2400.0
       },
       {
           'instrument_token': 779521,  # Example: INFY on NSE
           'buy_price': 1500.0,
           'sell_price': 1400.0
       }
   ]
   ```

## Usage

To run the script, simply execute the `main.py` file:

```bash
python main.py
```

The script will connect to the Kite WebSocket, subscribe to the specified instrument tokens, and start tracking real-time prices. When a breakout condition is met, a notification will be sent to your Telegram channel.

## Disclaimer

This script is for educational purposes only. Do not use it for actual trading without proper testing and risk management.
