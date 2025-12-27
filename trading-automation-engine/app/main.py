import asyncio
import signal
from engine import start_engine
from logger import logger

def shutdown():
    logger.warning("Shutdown signal received")

async def main():
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, shutdown)

    await start_engine()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.warning("Engine stopped")
