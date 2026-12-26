# Ride-Hailing Dynamic Surge Pricing Prediction (Uber & Lyft Boston)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B.svg)](https://streamlit.io/)

## Executive Summary
This project builds an end-to-end Machine Learning system to predict **ride-hailing fares (`price`)** and analyze **dynamic surge pricing (`surge_multiplier`)** for **Uber** and **Lyft** in Boston, MA, using real-world trip telemetry combined with hourly weather data (`rideshare_kaggle.csv`).

---

## Project Structure
```text
├── app/                    # Streamlit web application for live predictions
├── data/
│   └── processed/          # Cleaned & feature-engineered dataset
├── docs/                   # Handover documentation (English)
│   ├── figures/            # EDA & evaluation plots
│   ├── 01_data_dictionary.md
│   ├── 02_eda_report.md
│   ├── 03_model_card.md
│   └── 04_deployment_guide.md
├── models/                 # Trained ML models & preprocessing artifacts
├── src/                    # Source code (EDA, preprocessing, training)
├── README.md
└── requirements.txt
```

---

## Quickstart
```bash
pip install -r requirements.txt
python3 src/eda.py
python3 src/train.py
streamlit run app/streamlit_app.py
```

---

## Documentation Index
1. [Data Dictionary](docs/01_data_dictionary.md)
2. [Exploratory Data Analysis (EDA) Report](docs/02_eda_report.md)
3. [Model Card & Evaluation Report](docs/03_model_card.md)
4. [Deployment & User Guide](docs/04_deployment_guide.md)
