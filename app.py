import streamlit as st
import pandas as pd


@st.cache_data
def read_file(path):
    return pd.read_csv(path)

df = read_file('data.csv')
st.dataframe(df)

@st.cache_data
def prepare_data(df):
    return (
        df[df['price'] > 500]
        .groupby('category')['price']
        .sum()
        .sort_values(ascending=False)
    )

category_sales = prepare_data(df)

st.bar_chart(category_sales)