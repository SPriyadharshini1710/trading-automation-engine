class SimpleStrategy:
    def __init__(self, name: str):
        self.name = name
        self.position = 0

    def decide(self, price: float) -> str:
        if price < 99:
            return "BUY"
        elif price > 101:
            return "SELL"
        return "HOLD"
