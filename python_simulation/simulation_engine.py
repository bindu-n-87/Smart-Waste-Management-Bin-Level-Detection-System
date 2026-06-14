import time
from python_simulation.sensor_model import get_distance
from python_simulation.logic_engine import calculate_fill, get_status
from python_simulation.data_logger import log_data
from datetime import datetime

from python_simulation.alert_engine import get_alert_level, trigger_actions

from python_simulation.cloud_uploader import upload_to_cloud

from python_simulation.analytics_engine import load_data, generate_summary
from python_simulation.report_generator import generate_pdf_report
from python_simulation.analytics_engine import generate_graph

def run_simulation():
    print("Starting Smart Waste Simulation...\n")

    file_path = "data/bin_log.csv"

    # create header once
    with open(file_path, "w") as f:
        f.write("Time,Distance,Fill%,Status,Alert\n")

    while True:
        distance = get_distance()
        fill = calculate_fill(distance)
        status = get_status(fill)

        alert = get_alert_level(fill)
        action = trigger_actions(alert)

        upload_status = upload_to_cloud(distance, fill, status, alert)

        print(f"""
        Distance: {distance} cm
        Fill: {fill}%
        Status: {status}
        Alert: {alert}
        Action: {action}
        """)

        print("Cloud Upload Status:", upload_status)

        log_data(file_path, [
            datetime.now(),
            distance,
            fill,
            status,
            alert
        ])

        time.sleep(5)

df = load_data()
summary = generate_summary(df)

generate_graph(df)
generate_pdf_report(summary)

print("Report + Graph generated successfully!")