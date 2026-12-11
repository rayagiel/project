"""
This will take 2 inputs: location(city) and workout time

it will use the workout information to call the analysis functions and provide a list of 
menu items


it will use the location with the locator functions to find the closest four panera breads
and show them on a map
"""

import folium
import streamlit as st
import pandas as pd
from streamlit_folium import st_folium
from pipeline_code.analysis import filter_menu
from pipeline_code.locator import api_call, extract_locations

menu = pd.read_csv("cache/menu/panera_menu_classified.csv")

st.title("What should you order at Panera?")
st.text("Based on when you are working out, the app will suggest menu items for you to order. Three to four hours before, it will be an item with high protein and carbrs and a moderate amount of fats. One to two hours before, the item will be low in fat and moderate in carbs and protien. Immediately before, the item will be low in protein, carbs, and fats. Post workout items are the same as items for 3-4 hours before.")
tab1, tab2, tab3 = st.tabs(["Menu Selector", "Panera Finder", "Full Menu"])


with tab1:
    st.header("Menu Selector")
    time = st.selectbox("When are you working out?", ["In 3-4 Hours", "In 1-2 Hours", "Right Now", "Post Workout"],
                        index = None, placeholder="Select when you are working out.")ss -ltnp | grep -E "8501|38501"
    if time:
        if time == "In 3-4 Hours":
            when = "well before"
        if time == "In 1-2 Hours":
            when = "before"
        if time == "Right Now":
            when = "right before"
        if time == "Post Workout":
            when = "post workout"
        filtered = filter_menu(menu, when)
        options = []
        st.write("item | cals | carbs | fats | protein")
        for row in filtered.itertuples():
            item = row.item.replace("-", " ").title()
            calories = row.calories
            carbs = row.carbs
            fats = row.fat
            protein = row.protein
            cals = f" {calories} cal"
            carbs = f" {carbs} grams"
            fats = f" ({fats} grams)"
            protein = f" {protein} grams"
            options.append(item + "| " + cals + "| " + carbs + "| " + fats + "| " + protein)
        st.subheader("Menu Options")
        for i in options:
            st.write(i + " ")
                
with tab2:
    st.title("Find Panera Locations Near You")
    location = st.text_input("Enter your city")
    if location:
        data = api_call(location)
        locations = extract_locations(data)
        loc1, loc2, loc3, loc4 = st.tabs(["Location 1", "Location 2", "Location 3", "Location 4"])
        with loc1:
            st.write(locations[0]["address"].upper())
            start = (locations[0]["lat"], locations[0]["lon"])
            map1 = folium.Map(location=start, zoom_start=14, tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
                attr="Tiles © Esri",
            )
            folium.Marker([locations[0]["lat"], locations[0]["lon"]], popup=locations[0]["address"]).add_to(map1)
            st_folium(map1)
        with loc2:
            st.write(locations[1]["address"].upper())
            start = (locations[1]["lat"], locations[1]["lon"])
            map1 = folium.Map(location=start, zoom_start=14, tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
                attr="Tiles © Esri",
            )
            folium.Marker([locations[1]["lat"], locations[1]["lon"]], popup=locations[1]["address"]).add_to(map1)
            st_folium(map1)
        with loc3:
            st.write(locations[2]["address"].upper())
            start = (locations[2]["lat"], locations[2]["lon"])
            map1 = folium.Map(location=start, zoom_start=14, tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
                attr="Tiles © Esri",
            )
            folium.Marker([locations[2]["lat"], locations[2]["lon"]], popup=locations[2]["address"]).add_to(map1)
            st_folium(map1)
        with loc4:
            st.write(locations[3]["address"].upper())
            start = (locations[3]["lat"], locations[3]["lon"])
            map1 = folium.Map(location=start, zoom_start=14, tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
                attr="Tiles © Esri",
            )
            folium.Marker([locations[3]["lat"], locations[3]["lon"]], popup=locations[3]["address"]).add_to(map1)
            st_folium(map1)
        
        
with tab3:
    st.header("Full Menu")
    options = []
    st.write("item | cals | carbs | fats | protein")
    for row in menu.itertuples():
        item = row.item.replace("-", " ").title()
        calories = row.calories
        carbs = row.carbs
        fats = row.fat
        protein = row.protein
        cals = f" {calories} cal"
        carbs = f" {carbs} grams"
        fats = f" {fats} grams"
        protein = f" {protein} grams"
        options.append(item + " | " + cals + " | " + carbs + " | " + fats + " | " + protein)
        for i in options:
            st.write(i)
