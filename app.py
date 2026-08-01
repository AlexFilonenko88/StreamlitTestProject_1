import streamlit as st
import pandas as pd


@st.cache_data
def read_file(path):
    return pd.read_csv(path)

df = read_file('data.csv')
st.dataframe(df)

# @st.cache_data
# def prepare_data(df):
#     return (
#         df[df['price'] > 500]
#         .groupby('category')['price']
#         .sum()
#         .sort_values(ascending=False)
#     )

# category_sales = prepare_data(df)

# st.bar_chart(category_sales)

category = st.selectbox('Категория', df['category'].unique())

@st.cache_data
def calculate_sales(df, category):
    return (
        df[df['category'] == category]
        .groupby('product')['price']
        .sum()
    )

sales = calculate_sales(df, category)

st.bar_chart(sales)