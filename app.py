import streamlit as st
import pandas as pd

st.title("project")

df = pd.read_csv("heat data.csv")

st.dataframe(df)

st.map(df[["lat", "lon"]])