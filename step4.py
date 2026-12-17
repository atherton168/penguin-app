"""Checkpoint after step 4: Page layout: sidebar filter, a row of columns, tabs.

Fell behind? Copy this whole file into app/my_app.py and carry on.
Run: streamlit run app/step4.py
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

# ---- Step 4: Page layout: sidebar filter, a row of columns, tabs -----

with st.sidebar:
    chosen_column = st.selectbox("Numeric column", NUMERIC, index=3)
    species = st.multiselect("Species", df["species"].unique(),
                             default=df["species"].unique())
    view = df[df["species"].isin(species)]
    st.download_button("Download filtered CSV",
                       view.to_csv(index=False),
                       file_name="penguins_filtered.csv",
                       mime="text/csv")

if view.empty:
    st.warning("Select at least one species in the sidebar.")
    st.stop()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Penguins", len(view))
col2.metric("Species", view["species"].nunique())
col3.metric("Islands", view["island"].nunique())
col4.metric("Missing values", int(view.isna().sum().sum()))

# one tab per chart, plus the two prediction tabs
(tab_bar, tab_hist, tab_box, tab_heatmap, tab_scatter, tab_qq,
 tab_species, tab_mass) = st.tabs(
    ["Bar chart", "Histogram", "Box plot", "Heatmap", "Scatter plot",
     "Q-Q plot", "Predict species", "Predict body mass"])
