import streamlit as st
import numpy as np

st.title("🏠 House price prediction")

#inputs

Area=st.number_input("enter area (in sqrf)")
Bedrooms=st.number_input("enter the number of bedrooms",1,10)
Bathrooms=st.number_input("enter the number of bathrooms",1,10)

# Dummy logic (replace later with ML model)
def predict_price(Area,Bedrooms,Bathrooms):
    price = (Area * 3000) + (Bedrooms *50000) + (Bathrooms * 30000)
    return price

# Button
if st.button("predict price"):
    result= predict_price(Area,Bedrooms,Bathrooms)
    st.success(f"The predicted price of the house is : ₹ {result:,.2f}")