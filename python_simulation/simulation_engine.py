import time
from python_simulation.sensor_model import get_distance
from python_simulation.logic_engine import calculate_fill, get_status
from python_simulation.data_logger import log_data
from datetime import datetime

def run_simulation():
    print("Starting Smart Waste Simulation...\n")

    file_path = "data/bin_log.csv"

    # create header once
    with open(file_path, "w") as f:
        f.write("Time,Distance,Fill%,Status\n")

    while True:
        distance = get_distance()
        fill = calculate_fill(distance)
        status = get_status(fill)

        print(f"Distance: {distance} cm | Fill: {fill}% | Status: {status}")

        log_data(file_path, [
            datetime.now(),
            distance,
            fill,
            status
        ])

        time.sleep(2)