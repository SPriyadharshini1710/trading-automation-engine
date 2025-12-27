# Trading Automation Engine

## Overview
A mini trading automation engine built with Python asyncio.
Supports concurrent strategy execution, simulated market data,
basic risk management, logging, and Docker-based deployment.

## Features
- Async market data simulation
- Concurrent strategy execution
- Risk management controls
- Graceful shutdown
- Dockerized execution

## Run locally
```bash
python app/main.py

## Run Docker
docker build -t trading-engine .
docker run trading-engine


## Configuration (Environment Variables)

| Variable | Description | Default |
|-------|------------|---------|
| MARKET_SYMBOL | Trading symbol | FAKE |
| START_PRICE | Initial price | 100 |
| MAX_POSITION | Max open positions | 5 |
| TICK_INTERVAL | Market update seconds | 1 |

## Example Docker Run with Config
docker run -e MAX_POSITION=3 -e TICK_INTERVAL=0.5 trading-engine
