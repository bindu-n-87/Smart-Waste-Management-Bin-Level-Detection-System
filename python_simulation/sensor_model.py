import random

BIN_HEIGHT = 30

def get_distance():
    """
    Simulates HC-SR04 ultrasonic sensor reading
    Returns distance in cm
    """
    return round(random.uniform(2, BIN_HEIGHT), 2)