import asyncio
import random
from config import START_PRICE, TICK_INTERVAL
class MarketData:
    def __init__(self, symbol):
#     def __init__(self, symbol: str, start_price: float = 100.0):
        self.symbol = symbol
#         self.price = start_price
        self.price = START_PRICE

    async def stream(self):
        while True:
            self.price += random.uniform(-1, 1)
            yield round(self.price, 2)
#             await asyncio.sleep(1)
            await asyncio.sleep(TICK_INTERVAL)
 

 
