import asyncio
from market_data import MarketData
from strategy import SimpleStrategy
from risk import RiskManager
from logger import logger

async def run_strategy(strategy, market, risk):
    async for price in market.stream():
        action = strategy.decide(price)

        if risk.allow_trade(strategy.position, action):
            if action == "BUY":
                strategy.position += 1
            elif action == "SELL":
                strategy.position -= 1

        logger.info(
            f"{strategy.name} | Price: {price} | Action: {action} | Position: {strategy.position}"
        )

async def start_engine():
    market = MarketData("FAKE")
    risk = RiskManager()

    strategies = [
        SimpleStrategy("Strategy-1"),
        SimpleStrategy("Strategy-2")
    ]

    await asyncio.gather(
        *(run_strategy(strategy, market, risk) for strategy in strategies)
    )
