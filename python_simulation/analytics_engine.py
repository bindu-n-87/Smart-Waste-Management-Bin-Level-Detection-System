import pandas as pd

import matplotlib.pyplot as plt

def load_data(file_path="data/bin_log.csv"):
    df = pd.read_csv(file_path)
    return df


def generate_summary(df):
    summary = {
        "total_records": len(df),
        "avg_fill": df["Fill%"].mean(),
        "max_fill": df["Fill%"].max(),
        "min_fill": df["Fill%"].min(),
        "full_bins_count": len(df[df["Status"] == 2]),
        "warning_count": len(df[df["Alert"] == 1]),
        "critical_count": len(df[df["Alert"] == 2]),
    }
    return summary


def generate_graph(df):
    plt.figure()

    plt.plot(df["Fill%"], marker="o")
    plt.title("Bin Fill Percentage Over Time")
    plt.xlabel("Time Step")
    plt.ylabel("Fill %")

    plt.grid(True)

    plt.savefig("outputs/fill_trend.png")
    plt.close()