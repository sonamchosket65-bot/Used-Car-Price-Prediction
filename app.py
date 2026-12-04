
import streamlit as st
import pandas as pd
import joblib


model = joblib.load('car_price_model.pkl')


st.title("🚗 Used Car Price Prediction")
st.write("Enter your car details to estimate its selling price.")


car_age = st.number_input(
    "Car Age (Years)", min_value=0, max_value=30, value=3
)

kilometers = st.number_input(
    "Kilometers Driven", min_value=0, value=30000
)

mileage = st.number_input(
    "Mileage (km/l)", min_value=1.0, max_value=50.0, value=20.0
)


if st.button("Predict Car Price"):

    input_data = pd.DataFrame({
        'Car_Age': [car_age],
        'Kilometers_Driven': [kilometers],
        'Mileage': [mileage]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Estimated Car Price: ₹{prediction[0]:.2f} Lakhs"
    )
