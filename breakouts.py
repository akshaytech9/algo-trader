# breakouts.py

# List of breakout conditions
# Each condition is a dictionary with the following keys:
# - instrument_token: The instrument token of the scrip
# - buy_price: The price above which a BUY signal is generated
# - sell_price: The price below which a SELL signal is generated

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
