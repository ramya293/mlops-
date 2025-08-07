import streamlit as st
import pandas as pd
import pickle


with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("House Price Predictor")

area = st.number_input("Area (sq ft)", min_value=500, max_value=5000, step=100)
bedrooms = st.number_input("Number of Bedrooms", min_value=1, max_value=10, step=1)
location = st.selectbox("Location", ["Urban", "SubUrban"])


def preprocess_input(area, bedrooms, location):
    df = pd.DataFrame([[area, bedrooms, location]], columns=['area', 'bedrooms', 'location'])
    df = pd.get_dummies(df)
    
    for col in ['location_SubUrban', 'location_Urban']:
        if col not in df.columns:
            df[col] = 0
    return df

if st.button("Predict Price"):
    input_df = preprocess_input(area, bedrooms, location)
    prediction = model.predict(input_df)[0]
    st.success(f"Estimated House Price: ${int(prediction):,}")
