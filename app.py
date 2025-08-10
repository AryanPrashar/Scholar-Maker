import streamlit as st
import json
import os

# List of scholarships

SCHOLARSHIP_LIST = 'sample_scholarship.json'

def load_scholarships():

# Finds and returns schoalrships

    if os.path.exists(SCHOLARSHIP_LIST):
        with open (SCHOLARSHIP_LIST, 'r') as f:
            return json.load
    return []

    # Seperates and organizes your workflow

st.set_page_config(layout = "wide", page_title = "AI Scholarship Assitant")
st.title("AI Powered Scholar Maker")
st.write("This tool assists with your search for scholarships and improves your essays")

tab1, tab2 = st.tabs(["Resume Analyzer & Scholarship Finder", "Essay Reviewer"])

with tab1:
    st.header("Lets Analyze Your Resume & Find Matches For You")

with tab2:
    st.header("Lets Review Your Essays")
