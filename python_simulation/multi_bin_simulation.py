import random
import time
import csv
import os
from datetime import datetime

BIN_HEIGHT = 30
NUM_BINS = 5

# Ensure data folder exists (IMPORTANT FIX)
os.makedirs("data", exist_ok=True)

FILE_PATH = os.path.join("data", "multi_bin_log.csv")


def generate_bin_data(bin_id):
    """
    Simulates one smart bin sensor reading
    """

    distance = round(random.uniform(2, BIN_HEIGHT), 2)
    fill = round((1 - distance / BIN_HEIGHT) * 100, 2)

    # Status encoding (industry standard numeric)
    if fill < 50:
        status = 0   # EMPTY
        alert = 0    # NORMAL
    elif fill < 80:
        status = 1   # MEDIUM
        alert = 1    # WARNING
    else:
        status = 2   # FULL
        alert = 2    # CRITICAL

    return [
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        bin_id,
        distance,
        fill,
        status,
        alert
    ]


def run_multi_bin_simulation():
    print("Starting Multi-Bin Smart Waste Simulation...\n")

    # Create CSV file with header safely
    with open(FILE_PATH, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Time", "BinID", "Distance", "Fill%", "Status", "Alert"])

    try:
        while True:
            with open(FILE_PATH, "a", newline="") as f:
                writer = csv.writer(f)

                for bin_id in range(1, NUM_BINS + 1):
                    row = generate_bin_data(bin_id)
                    writer.writerow(row)

                    print(
                        f"Bin {bin_id} | "
                        f"Distance: {row[2]} cm | "
                        f"Fill: {row[3]}% | "
                        f"Status: {row[4]} | "
                        f"Alert: {row[5]}"
                    )

            print("-" * 60)
            time.sleep(3)

    except KeyboardInterrupt:
        print("\nSimulation stopped safely.")


# Optional direct run support
if __name__ == "__main__":
    run_multi_bin_simulation()