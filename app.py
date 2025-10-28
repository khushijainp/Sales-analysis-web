import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Data Analysis Dashboard", layout="wide")
st.title("📊 Sales Data Analysis Dashboard")

uploaded_file = st.file_uploader("Upload your sales data (CSV file)", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ File uploaded successfully!")

    st.write("### Preview of Data")
    st.dataframe(df.head())

    st.sidebar.header("Filters")
    x_col = st.sidebar.selectbox("Select X-axis column", df.columns)
    y_col = st.sidebar.selectbox("Select Y-axis column", df.columns)

    fig = px.bar(df, x=x_col, y=y_col, title=f"{y_col} by {x_col}", color=x_col)
    st.plotly_chart(fig, use_container_width=True)

    st.write("### Summary Statistics")
    st.write(df.describe())
else:
    st.info("Please upload a CSV file to begin analysis.")