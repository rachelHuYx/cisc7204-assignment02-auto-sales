"""Rebuild Assignment 02 sales summaries from the IBM Skills Network lab CSV."""
import argparse
from pathlib import Path

import pandas as pd


def summarize(source, destination):
    sales = pd.read_csv(source, usecols=["Recession", "Vehicle_Type", "Automobile_Sales"])
    period_means = sales.groupby("Recession", as_index=False)["Automobile_Sales"].mean()
    vehicle_means = sales.groupby(["Vehicle_Type", "Recession"])["Automobile_Sales"].mean().unstack()
    vehicle_means = vehicle_means.rename(columns={0: "Non-recession mean", 1: "Recession mean"})
    vehicle_means["Decline (%)"] = 100 * (1 - vehicle_means["Recession mean"] / vehicle_means["Non-recession mean"])
    order = ["SuperMiniCar", "SmallFamilyCar", "MediumFamilyCar", "ExecutiveCar", "Sports"]
    destination.mkdir(parents=True, exist_ok=True)
    period_means.to_csv(destination / "period-means.csv", index=False)
    vehicle_means.loc[order].to_csv(destination / "vehicle-means.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Path to the course automobile-sales.csv")
    parser.add_argument("--output", type=Path, default=Path("data"))
    args = parser.parse_args()
    summarize(args.source, args.output)
