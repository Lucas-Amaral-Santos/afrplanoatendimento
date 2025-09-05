import pandas as pd
import numpy as np
import streamlit as st


uploaded_atend_ind = st.file_uploader("Atendimentos individuais: ")
uploaded_sus = st.file_uploader("Tabela do SUS: ")

if uploaded_atend_ind is not None and uploaded_sus is not None:
    df_atend_ind = pd.read_excel(uploaded_atend_ind, skiprows=1, skipfooter=1)
    df_sus = pd.read_excel(uploaded_sus, sheet_name='Cod', skiprows=3)

    df_produtos = df_atend_ind.join(df_sus.set_index('Novo Código'), on='Procedimento', how='left')
    df_produtos = df_produtos.dropna()
    df_produtos['Novo Código.1'] = df_produtos['Novo Código.1'].astype(int)

    st.dataframe(df_produtos)

    df_merge = pd.merge(df_produtos.groupby(['Novo Código.1'])['VALOR'].sum().to_frame(), df_produtos.groupby(['Novo Código.1'])['VALOR'].count().to_frame(), left_index=True, right_index=True, how='outer')
    df_merge.columns = ['VALOR', 'QUANTIDADE']
    st.dataframe(df_merge.sort_values(by=['VALOR'], ascending=False))
