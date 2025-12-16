import streamlit as st
import pickle
import numpy as np

# Page config
st.set_page_config(page_title="Delivery Time Prediction", layout="centered")

st.title("🚚 Delivery Time Prediction App")
st.write("Order details fill karo aur delivery time guess karo")

# Load model (optional)
# model = pickle.load(open("model.pkl", "rb"))

# UI Inputs
distance = st.number_input("📍 Distance (in km)", min_value=0.0, step=0.5)

traffic = st.selectbox(
    "🚦 Traffic Level",
    ["Low", "Medium", "High"]
)

weather = st.selectbox(
    "🌦️ Weather Condition",
    ["Clear", "Rainy", "Storm"]
)

vehicle = st.selectbox(
    "🛵 Delivery Vehicle",
    ["Bike", "Car", "Van"]
)

# Encode inputs (dummy encoding)
traffic_map = {"Low": 1, "Medium": 2, "High": 3}
weather_map = {"Clear": 1, "Rainy": 2, "Storm": 3}
vehicle_map = {"Bike": 1, "Car": 2, "Van": 3}

# Predict button
if st.button("⏱️ Predict Delivery Time"):
    
    input_data = np.array([
        distance,
        traffic_map[traffic],
        weather_map[weather],
        vehicle_map[vehicle]
    ]).reshape(1, -1)

    # Dummy logic (replace with ML model)
    delivery_time = (distance * 5) + (traffic_map[traffic] * 10)

    # ML model use karna ho to:
    # delivery_time = model.predict(input_data)[0]

    st.success(f"📦 Estimated Delivery Time: **{round(delivery_time, 2)} minutes**")
