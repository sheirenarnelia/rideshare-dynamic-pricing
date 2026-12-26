"""Streamlit web application for Uber & Lyft Dynamic Fare Prediction."""

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Uber & Lyft Fare Predictor",
    page_icon="🚕",
    layout="centered",
)


@st.cache_resource
def load_model():
    return joblib.load("models/price_model.joblib")


st.title("🚕 Uber & Lyft Fare & Surge Predictor")
st.markdown(
    "Predict ride-hailing fares (`price` in USD) for **Boston, MA** based on "
    "service tier, route, distance, time of day, and weather conditions."
)

col1, col2 = st.columns(2)

with col1:
    cab_type = st.selectbox("Cab Type", ["Uber", "Lyft"])
    if cab_type == "Uber":
        name = st.selectbox("Service Tier", ["UberPool", "UberX", "UberXL", "Black", "Black SUV", "WAV"])
    else:
        name = st.selectbox("Service Tier", ["Shared", "Lyft", "Lyft XL", "Lux", "Lux Black", "Lux Black XL"])

    locations = [
        "Back Bay", "Beacon Hill", "Boston University", "Fenway",
        "Financial District", "Haymarket Square", "North End",
        "North Station", "Northeastern University", "South Station",
        "Theatre District", "West End",
    ]
    source = st.selectbox("Pickup Location", locations, index=0)
    destination = st.selectbox("Drop-off Location", locations, index=4)
    distance = st.slider("Distance (miles)", min_value=0.2, max_value=8.0, value=2.2, step=0.1)

with col2:
    hour = st.slider("Hour of Day", min_value=0, max_value=23, value=18)
    short_summary = st.selectbox(
        "Weather Condition",
        ["Clear", "Partly Cloudy", "Mostly Cloudy", "Overcast", "Light Rain", "Rain", "Drizzle", "Foggy"],
    )
    precip_intensity = st.slider(
        "Precipitation Intensity (in/hr)",
        min_value=0.0,
        max_value=0.3,
        value=0.12 if "Rain" in short_summary else 0.0,
        step=0.01,
    )
    precip_prob = 1.0 if precip_intensity > 0 else 0.0
    temperature = st.slider("Temperature (°F)", min_value=20.0, max_value=70.0, value=42.0, step=1.0)
    surge_multiplier = st.selectbox(
        "Surge Multiplier",
        [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0],
        index=0,
        disabled=(cab_type == "Uber"),
    )

if cab_type == "Uber":
    surge_multiplier = 1.0

is_peak_hour = int((7 <= hour <= 9) or (17 <= hour <= 20))
is_rain = int(precip_intensity > 0)

if st.button("Predict Ride Fare", type="primary", use_container_width=True):
    model = load_model()
    input_df = pd.DataFrame(
        [
            {
                "cab_type": cab_type,
                "name": name,
                "source": source,
                "destination": destination,
                "distance": distance,
                "hour": hour,
                "short_summary": short_summary,
                "precipIntensity": precip_intensity,
                "precipProbability": precip_prob,
                "temperature": temperature,
                "humidity": 0.75,
                "windSpeed": 6.5,
                "visibility": 9.0,
                "is_peak_hour": is_peak_hour,
                "is_rain": is_rain,
                "surge_multiplier": surge_multiplier,
            }
        ]
    )

    pred_price = max(2.5, float(model.predict(input_df)[0]))

    st.divider()
    m1, m2, m3 = st.columns(3)
    m1.metric("Estimated Fare", f"${pred_price:.2f}")
    m2.metric("Surge Multiplier", f"{surge_multiplier:.2f}x")
    m3.metric("Peak Hour", "Yes" if is_peak_hour else "No")
