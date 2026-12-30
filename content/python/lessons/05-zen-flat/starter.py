def can_refill(rx, today):
    if rx is not None:
        if rx["fills_left"] > 0:
            if today >= rx["last_fill"] + rx["days"]:
                return True
            else:
                return False
        else:
            return False
    else:
        return False
