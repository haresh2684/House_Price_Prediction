import pandas as pd
import pickle as pk
import streamlit as st

# Load model
model = pk.load(open(r'C:\Haresh\Projects\Bangalore House Prediction\House_prediction_model.pk1','rb'))



st.header('🏠 Bangalore House Predictor')

# Load data
data = pd.read_csv(r'C:\Haresh\Projects\Bangalore House Prediction\Cleaned_data.csv')

loc = st.selectbox('Choose the location', data['location'].unique())
sqft = st.number_input('Enter No of Sqft')
beds = st.number_input('Enter No of Bedrooms')
bath = st.number_input('Enter No of Bathrooms')
balc = st.number_input('Enter No of Balconies')

input_df = pd.DataFrame([[loc, sqft, bath, balc, beds]], 
                        columns=['location','total_sqft','bath','balcony','bedrooms'])

if st.button("Predict Price"):
    output = model.predict(input_df)
    out_str = f"💰 Price of the House is ₹ {output[0]*100000:,.0f}"
    st.success(out_str)
