# deploy_model_app.py
 
# Step 1: Import necessary libraries
import streamlit as st
import pandas as pd
import joblib
 
# Step 2: Load the trained model
model = joblib.load('model-reg-67130701907.pkl')  # Replace with actual file name if needed
 
# Streamlit UI
st.title("Sales Prediction Based on Ad Spend")
 
# Step 3: Input values
st.write("Adjust the ad spend values below:")
 
youtube = st.slider('YouTube Spend', 0, 100, 50)
tiktok = st.slider('TikTok Spend', 0, 100, 50)
instagram = st.slider('Instagram Spend', 0, 100, 50)
 
# Step 4: Create input DataFrame
input_data = pd.DataFrame({
    'youtube': [youtube],
    'tiktok': [tiktok],
    'instagram': [instagram]
})
 
# Step 5: Make prediction
if st.button('Predict Sales'):
    prediction = model.predict(input_data)
    st.success(f"Estimated Sales: {prediction[0]:.2f}")
