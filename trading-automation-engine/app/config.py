import os

MARKET_SYMBOL = os.getenv("MARKET_SYMBOL", "FAKE")
START_PRICE = float(os.getenv("START_PRICE", 100))
MAX_POSITION = int(os.getenv("MAX_POSITION", 5))
TICK_INTERVAL = float(os.getenv("TICK_INTERVAL", 1))
