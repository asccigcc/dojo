def can_refill(rx, today):
    if rx is None or rx["fills_left"] <= 0:
        return False
    return today >= rx["last_fill"] + rx["days"]
