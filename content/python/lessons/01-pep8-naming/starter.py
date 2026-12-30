class refill_tracker:
    def __init__(self):
        self.fills = {}

    def addFill(self, rxId, Day):
        self.fills.setdefault(rxId, []).append(Day)

    def lastFill(self, rxId):
        Days = self.fills.get(rxId, [])
        return max(Days) if Days else None
