# 02. Exploratory Data Analysis (EDA) Report

## Key Findings

### 1. Data Cleaning Summary
- **Initial rows:** 693,071
- **Dropped rows:** 55,095 (missing `price`)
- **Final clean rows:** 637,976

### 2. Uber vs. Lyft Pricing & Surge Behavior
| Cab Type | Avg Price (USD) | Avg Surge Multiplier | Avg Distance (miles) |
| :--- | :---: | :---: | :---: |
| **Lyft** | 17.35 | 1.031 | 2.187 |
| **Uber** | 15.80 | 1.000 | 2.191 |

> **Important Finding:** In this dataset, `surge_multiplier > 1.0` is recorded exclusively for **Lyft** rides, whereas **Uber** rides have `surge_multiplier = 1.000` across all records.

### 3. Weather Impact on Price & Surge
Average prices across weather conditions (`Clear`: `$16.49`, `Rain`: `$16.54`, `Light Rain`: `$16.56`, `Mostly Cloudy`: `$16.59`) show minimal variance on their own. This indicates that **service tier (`name`), trip `distance`, and route (`source`/`destination`)** are far stronger predictors of `price` than weather alone.

### 4. Visualizations
- ![Average Price by Weather](figures/price_by_weather.png)
- ![Surge Frequency by Weather](figures/surge_by_weather.png)
- ![Average Price by Hour and Cab Type](figures/price_by_hour_cab.png)
