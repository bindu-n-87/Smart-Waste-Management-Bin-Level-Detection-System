BIN_HEIGHT = 30

def calculate_fill(distance):
    fill = (1 - distance / BIN_HEIGHT) * 100
    return round(max(0, min(100, fill)), 2)


def get_status(fill):
    if fill < 50:
        return 0   # EMPTY
    elif fill < 80:
        return 1   # MEDIUM
    else:
        return 2   # FULL