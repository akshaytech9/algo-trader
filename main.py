import logging
from kiteconnect import KiteTicker
import config
import breakouts
import telegram_bot

# Configure logging
logging.basicConfig(level=logging.INFO)

def on_ticks(ws, ticks):
    """Callback function to handle incoming ticks."""
    logging.info("Ticks: {}".format(ticks))
    for tick in ticks:
        check_breakout_conditions(tick)

def on_connect(ws, response):
    """Callback function for successful connection."""
    logging.info("Successfully connected to WebSocket.")
    # Subscribe to a list of instrument tokens from breakouts.py
    instrument_tokens = [condition['instrument_token'] for condition in breakouts.breakout_conditions]
    ws.subscribe(instrument_tokens)
    ws.set_mode(ws.MODE_FULL, instrument_tokens)
    logging.info(f"Subscribed to instrument tokens: {instrument_tokens}")

def on_close(ws, code, reason):
    """Callback function for connection close."""
    logging.info("Connection closed: {code} - {reason}".format(code=code, reason=reason))

def on_error(ws, code, reason):
    """Callback function for connection error."""
    logging.error("Connection error: {code} - {reason}".format(code=code, reason=reason))

def check_breakout_conditions(tick):
    """Check for breakout conditions for the given tick."""
    instrument_token = tick['instrument_token']
    ltp = tick['last_price']

    for condition in breakouts.breakout_conditions:
        if condition['instrument_token'] == instrument_token:
            if ltp > condition['buy_price']:
                message = f"BUY Signal for {instrument_token}: LTP ({ltp}) > Buy Price ({condition['buy_price']})"
                logging.info(message)
                telegram_bot.send_message(message)
            elif ltp < condition['sell_price']:
                message = f"SELL Signal for {instrument_token}: LTP ({ltp}) < Sell Price ({condition['sell_price']})"
                logging.info(message)
                telegram_bot.send_message(message)

def main():
    """Main function to start the WebSocket connection."""
    # Initialize KiteTicker
    kws = KiteTicker(config.KITE_API_KEY, config.KITE_ACCESS_TOKEN)

    # Assign callbacks
    kws.on_ticks = on_ticks
    kws.on_connect = on_connect
    kws.on_close = on_close
    kws.on_error = on_error

    # Start the connection
    kws.connect(threaded=True)

if __name__ == "__main__":
    main()
