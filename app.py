import time
import streamlit as st
import pandas as pd


@st.cache_data
def read_file(path):
    if 'df' in st.session_state:
        return st.session_state['df']
    else:
        df = pd.read_csv(path)
        st.session_state['df'] = df
        return df

df = read_file('data.csv')

# message user
#  error warning info
st.success('Успешно обработан')


avg_price = df.price.mean()
total_quantity = df.quantity.sum()
revenue = (df.price * df.quantity).sum()

# progress bar
container = st.container()

progress = st.progress(0)
for value in [25, 50, 75, 100]:
    progress.progress(value)
    time.sleep(1)

with container:
    st.metric(
        'Средняя цена',
        f'{avg_price:,.2f}',
        delta='+12%'
    )

    st.metric(
        'Общее количество',
        total_quantity,
        delta='+15%'
    )

    st.metric(
        'Общая прибыль',
        f'${revenue:,.2f}',
        delta='+120%'
    )

# st.dataframe(
#     df,
#     column_config={
#         'price': st.column_config.NumberColumn('Цена',format='$ %.2f')
#     }
# )

agg_df = df.groupby('category').price.mean().reset_index()
edited_data = st.data_editor(
    df,
    num_rows='dynamic',
    disabled=['id']
)

st.download_button(
    'Скчать CSV',
    edited_data.to_csv(index=False),
    file_name='report.csv'
)