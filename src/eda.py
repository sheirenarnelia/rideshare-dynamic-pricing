"""Data Cleaning & Exploratory Data Analysis (EDA) for Uber & Lyft Boston dataset."""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

USE_COLS = [
    "cab_type",
    "name",
    "source",
    "destination",
    "distance",
    "hour",
    "day",
    "month",
    "short_summary",
    "precipIntensity",
    "precipProbability",
    "temperature",
    "humidity",
    "windSpeed",
    "visibility",
    "surge_multiplier",
    "price",
]


def run_eda(
    raw_path: str = "rideshare_kaggle.csv",
    clean_path: str = "data/processed/rideshare_clean.csv",
    fig_dir: str = "docs/figures",
) -> None:
    os.makedirs(os.path.dirname(clean_path), exist_ok=True)
    os.makedirs(fig_dir, exist_ok=True)

    print("1. Loading raw dataset...")
    df = pd.read_csv(raw_path, usecols=USE_COLS)
    initial_rows = len(df)

    print("2. Cleaning missing values in 'price'...")
    df = df.dropna(subset=["price"]).reset_index(drop=True)
    df["short_summary"] = df["short_summary"].str.strip()
    cleaned_rows = len(df)
    print(f"   Rows: {initial_rows:,} -> {cleaned_rows:,} (dropped {initial_rows - cleaned_rows:,} rows)")

    df.to_csv(clean_path, index=False)
    print(f"   Saved cleaned data -> {clean_path}")

    print("\n3. Summary by Weather (short_summary):")
    weather_stats = (
        df.groupby("short_summary")[["price", "surge_multiplier", "precipIntensity"]]
        .agg({"price": "mean", "surge_multiplier": "mean", "precipIntensity": "mean"})
        .round(3)
        .sort_values("price", ascending=False)
    )
    print(weather_stats.to_string())

    print("\n4. Summary by Cab Type:")
    cab_stats = df.groupby("cab_type")[["price", "surge_multiplier", "distance"]].mean().round(3)
    print(cab_stats.to_string())

    # Plotting on a 50,000-row sample for fast, clean rendering
    sample = df.sample(n=50000, random_state=42)
    sns.set_theme(style="whitegrid")

    # Plot 1: Average Price by Weather
    plt.figure(figsize=(9, 5))
    order = weather_stats.index.tolist()
    sns.barplot(data=sample, x="short_summary", y="price", order=order, hue="short_summary", palette="Blues_d", legend=False)
    plt.title("Average Ride Price (USD) by Weather Condition")
    plt.xlabel("Weather Condition")
    plt.ylabel("Average Price (USD)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(f"{fig_dir}/price_by_weather.png", dpi=150)
    plt.close()

    # Plot 2: Surge Multiplier > 1.0 rate by Weather
    surge_rate = (
        df.assign(is_surge=(df["surge_multiplier"] > 1.0).astype(int))
        .groupby("short_summary")["is_surge"]
        .mean()
        .mul(100)
        .sort_values(ascending=False)
        .reset_index()
    )
    plt.figure(figsize=(9, 5))
    sns.barplot(data=surge_rate, x="short_summary", y="is_surge", hue="short_summary", palette="Reds_d", legend=False)
    plt.title("Surge Pricing Frequency (%) by Weather Condition")
    plt.xlabel("Weather Condition")
    plt.ylabel("Rides with Surge > 1.0x (%)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(f"{fig_dir}/surge_by_weather.png", dpi=150)
    plt.close()

    # Plot 3: Average Price by Hour of Day & Cab Type
    plt.figure(figsize=(10, 5))
    hourly = df.groupby(["hour", "cab_type"])["price"].mean().reset_index()
    sns.lineplot(data=hourly, x="hour", y="price", hue="cab_type", marker="o")
    plt.title("Average Ride Price by Hour of Day (Uber vs Lyft)")
    plt.xlabel("Hour of Day (0-23)")
    plt.ylabel("Average Price (USD)")
    plt.xticks(range(0, 24, 2))
    plt.tight_layout()
    plt.savefig(f"{fig_dir}/price_by_hour_cab.png", dpi=150)
    plt.close()

    print(f"\nSaved 3 EDA figures to {fig_dir}/")


if __name__ == "__main__":
    run_eda()
