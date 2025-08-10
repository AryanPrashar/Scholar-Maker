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

st.set_page_config(layout = "wide", page_title = "AI Scholarship Assitant")
st.title("AI Powered Scholar Maker")
