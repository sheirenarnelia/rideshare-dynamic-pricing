# 01. Data Dictionary

## Dataset Overview
- **Source:** Kaggle — *Uber & Lyft Cab Prices (Boston, MA)* (`rideshare_kaggle.csv`)
- **Raw Records:** 693,071 rows, 57 columns
- **Cleaned Records:** 637,976 rows, 17 selected columns (`data/processed/rideshare_clean.csv`)
- **Cleaning Rule:** Dropped 55,095 rows where `price` was null (unmetered taxi records).

## Selected Feature Schema

| Column | Type | Description |
| :--- | :--- | :--- |
| `cab_type` | categorical | Ride-hailing provider (`Uber`, `Lyft`) |
| `name` | categorical | Service tier (e.g., `Shared`, `UberX`, `Lyft`, `Lux Black XL`) |
| `source` | categorical | Pickup neighborhood in Boston |
| `destination` | categorical | Drop-off neighborhood in Boston |
| `distance` | float | Trip distance in miles |
| `hour` | int | Hour of day (`0–23`) |
| `day` | int | Day of month |
| `month` | int | Month (`11` or `12`) |
| `short_summary` | categorical | Hourly weather description (e.g., `Clear`, `Rain`, `Overcast`) |
| `precipIntensity` | float | Precipitation intensity (inches/hour) |
| `precipProbability` | float | Probability of precipitation (`0.0–1.0`) |
| `temperature` | float | Temperature (°F) |
| `humidity` | float | Relative humidity (`0.0–1.0`) |
| `windSpeed` | float | Wind speed (mph) |
| `visibility` | float | Visibility (miles) |
| `surge_multiplier` | float | Dynamic surge multiplier (`1.00–3.00`; Lyft only in this dataset) |
| `price` | float | **Primary Target:** Trip fare in USD |
