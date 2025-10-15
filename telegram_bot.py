import telegram
import config

def send_message(message):
    """Sends a message to the specified Telegram chat."""
    try:
        bot = telegram.Bot(token=config.TELEGRAM_BOT_TOKEN)
        bot.send_message(chat_id=config.TELEGRAM_CHAT_ID, text=message)
    except Exception as e:
        print(f"Failed to send Telegram message: {e}")

if __name__ == '__main__':
    # For testing purposes
    send_message("This is a test message from the breakout detection script.")
