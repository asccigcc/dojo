class RefillTracker:
    def __init__(self):
        self.fills = {}

    def add_fill(self, rx_id, day):
        self.fills.setdefault(rx_id, []).append(day)

    def last_fill(self, rx_id):
        days = self.fills.get(rx_id, [])
        return max(days) if days else None
