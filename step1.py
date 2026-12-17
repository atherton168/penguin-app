"""Checkpoint after step 1: Getting started: page config, title, text.

Fell behind? Copy this whole file into app/my_app.py and carry on.
Run: streamlit run app/step1.py
"""
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import streamlit as sts
from scipy import stats

# ---- Step 1: Getting started: page config, title, text ---------------

st.set_page_config(page_title="Penguin Explorer", page_icon="🐧",
                   layout="wide")

st.title("Penguin Explorer 🐧")
st.write("Explore the Palmer Penguins data, then predict a "
         "penguin's **species** and **body mass**.")
st.markdown("Data: *Palmer Penguins* (Gorman et al., 2014)")
