# app.py

import streamlit as st
import datetime
from planner import generate_itinerary

st.set_page_config(page_title="AI Travel Planner", layout="centered")
st.title("✈️ AI-Based Travel Planner")
st.subheader("Plan smart trips using real-time AI 🧠")

# --- Input Form ---
with st.form("travel_form"):
    destination = st.text_input("Where do you want to go?")
    days = st.number_input("How many days?", min_value=1, max_value=30, value=3)
    start_date = st.date_input("Starting date", value=datetime.date.today())
    submit = st.form_submit_button("Generate Itinerary")

# --- Generate Output ---
if submit:
    if destination:
        with st.spinner("Planning your trip..."):
            itinerary = generate_itinerary(destination, days, start_date)
            if "Error" in itinerary:
                st.error(itinerary["Error"])
            else:
                st.success(f"🗺️ Here's your {days}-day plan to {destination}!")
                for day, plan in itinerary.items():
                    st.markdown(f"### 🗓️ {day}")
                    st.markdown(plan)
    else:
        st.warning("Please enter a destination.")
