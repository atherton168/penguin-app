"""Checkpoint after step 3: Load and display the data.

Fell behind? Copy this whole file into app/my_app.py and carry on.
Run: streamlit run app/step3.py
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

if st.sidebar.button("Click me"):  # True on a click
    clicks += 1
    st.session_state.clicks += 1

st.write(f"Normal variable: {clicks} · "
         f"session_state: {st.session_state.clicks}")

# ---- Step 3: Load and display the data -------------------------------

HERE = Path(__file__).parent


@st.cache_data
def load_data():
    return pd.read_csv(HERE / "data" / "penguins_size.csv",
                       na_values=".")


df = load_data()
st.dataframe(df, hide_index=True, height=250)

# the four number columns: the charts and the form use them later
NUMERIC = ["culmen_length_mm", "culmen_depth_mm",
           "flipper_length_mm", "body_mass_g"]
