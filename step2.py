"""Checkpoint after step 2: The rerun model: a button, a normal variable and session_state.

Fell behind? Copy this whole file into app/my_app.py and carry on.
Run: streamlit run app/step2.py
"""
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import streamlit as st
from scipy import stats

# ---- Step 1: Getting started: page config, title, text ---------------

st.set_page_config(page_title="Penguin Explorer", page_icon="🐧",
                   layout="wide")

st.title("Penguin Explorer 🐧")
st.write("Explore the Palmer Penguins data, then predict a "
         "penguin's **species** and **body mass**.")
st.markdown("Data: *Palmer Penguins* (Gorman et al., 2014)")

# ---- Step 2: The rerun model: a button, a normal variable and session_state ----

clicks = 0  # normal variable
if "clicks" not in st.session_state:
    st.session_state.clicks = 0  # first run only

if st.button("Click me"):  # True on a click
    clicks += 1
    st.session_state.clicks += 1

st.write(f"Normal variable: {clicks} · "
         f"session_state: {st.session_state.clicks}")

VALUES = ["A", "B",
           "C", "D"]

with st.sidebar:
    chosen_column = st.selectbox("Variables", VALUES, index=0)

