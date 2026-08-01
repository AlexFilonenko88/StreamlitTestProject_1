import streamlit as st
import pandas as pd


@st.cache_data
def read_file(path):
    return pd.read_csv(path)


df = read_file('data.csv')

st.dataframe(df)