import csv
from datetime import datetime

def log_data(file_path, data_row):
    """
    Appends data to CSV file
    """
    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(data_row)