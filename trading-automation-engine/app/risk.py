from config import MAX_POSITION

# class RiskManager:
#     def __init__(self, max_position: int = 5):
#         self.max_position = max_position

#     def allow_trade(self, position: int, action: str) -> bool:
#         if action == "BUY" and position >= self.max_position:
#             return False
#         if action == "SELL" and position <= 0:
#             return False
#         return True

class RiskManager:
    def __init__(self):
        self.max_position = MAX_POSITION

    def allow_trade(self, position, action):
        if action == "BUY" and position >= self.max_position:
            return False
        if action == "SELL" and position <= 0:
            return False
        return True