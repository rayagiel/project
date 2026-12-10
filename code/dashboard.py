"""
This will take 3 inputs: location(city), before or after workout, and how many hours 

it will use the workout information to call the analysis functions and provide a list of 
menu items


it will use the location with the locator functions to find the closest four panera breads
and show them on a map
"""

import streamlit as st

st.title("What should you order at Panera?")
st.text("Based on when you are going to workout, the app will suggest menu items for you to order.")
st.selectbox("When are you going to workout?", ["In 3-4 Hours", "In 1-2 Hours", "Now", "Just Finished"])