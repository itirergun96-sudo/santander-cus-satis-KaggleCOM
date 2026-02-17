# src/app.py

import streamlit as st
import pandas as pd
import joblib
import os
import numpy as np

# -----------------------
# Load model (src-safe)
# -----------------------
MODEL_PATH = os.path.join(os.path.dirname(__file__), "santander_model.pkl")
model = joblib.load(MODEL_PATH)

st.title("💳 Santander Customer Satisfaction Predictor")
st.write("Müşteri finansal özelliklerini gir → memnuniyet tahmini al")

st.info("Demo amaçlı: tüm feature’lar yerine özet giriş kullanılıyor")

# -----------------------
# Simplified input
# -----------------------
var15 = st.number_input("Customer Age (var15)", 18, 100, 35)
var3 = st.number_input("Customer Type (var3)", 1, 5, 2)
var38 = st.number_input("Financial Score (var38)", 0.0, 200000.0, 50000.0)

# -----------------------
# Build full feature vector
# -----------------------
if st.button("Predict Satisfaction"):

    # Model 369 feature bekliyor → eksikleri 0 ile dolduruyoruz
    data = pd.DataFrame(
        np.zeros((1, model.n_features_in_)),
        columns=model.feature_names_in_
    )

    # Kullanıcı girişlerini yerleştir
    if "var15" in data.columns:
        data["var15"] = var15
    if "var3" in data.columns:
        data["var3"] = var3
    if "var38" in data.columns:
        data["var38"] = var38

    pred = model.predict(data)[0]

    if pred == 1:
        st.error("Prediction: Unsatisfied Customer")
    else:
        st.success("Prediction: Satisfied Customer")
