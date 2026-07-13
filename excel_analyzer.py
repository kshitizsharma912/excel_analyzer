import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

upld=st.file_uploader("upload your document",type=["xlsx","xls"])
if upld is not None:
    df = pd.read_excel(upld)
    st.write(df.describe())
    st.write("total missing:",df.isna().sum().sum())
    st.write("total duplicates:",df.duplicated().sum())
    all_cols = df.columns.tolist()
    base=st.selectbox("choose a base object coloumn to find relation from other coloumns ",all_cols)  
    num_cols = df.select_dtypes(include=["number"]).columns.tolist()
    if st.button("Generate All Graphs"):
        for col in num_cols:
            st.write(f" {base}vs {col}")
            st.line_chart(df.set_index(base)[col])
        df_plot = df.groupby(base)[num_cols].mean()
        st.line_chart(df_plot)  