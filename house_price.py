import streamlit as st
import pandas as pd
import pickle
with open("house_price_model.pkl", "rb") as f:
    pipeline = pickle.load(f)
st.title("House Price Prediction App")

import os
import pickle
import streamlit as st

MODEL_PATH = "house_price_model.pkl"

if not os.path.exists(MODEL_PATH):
    st.error("Model file not found. Please check deployment files.")
    st.stop()

with open(MODEL_PATH, "rb") as f:
    pipeline = pickle.load(f)
YearBuilt = st.number_input("Year Built", 1900, 2024, 2015)
NumRooms = st.number_input("Number of Rooms", 1, 10, 3)
NumBathrooms = st.number_input("Number of Bathrooms", 1, 5, 2)
Area = st.number_input("Area (sq ft)", 100, 5000, 1200)
DistanceToCityCenter = st.number_input("Distance to City Center (km)", 0.0, 50.0, 10.0)

Location = st.selectbox("Location", ["Downtown", "Suburb", "Outskirts", "Countryside"])
Parking = st.selectbox("Parking", ["Street", "Garage", "None"])


if st.button("Predict Price"):
    input_df = pd.DataFrame([{
        "YearBuilt": YearBuilt,
        "NumRooms": NumRooms,
        "NumBathrooms": NumBathrooms,
        "Area": Area,
        "DistanceToCityCenter": DistanceToCityCenter,
        "Location": Location,
        "Parking": Parking,
        'HasGarage':0
    }])
    prediction = pipeline.predict(input_df)
    st.success(f"Predicted House Price: ₹{prediction[0]:,.0f}")
