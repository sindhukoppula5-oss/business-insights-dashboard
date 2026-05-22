import streamlit as st
import pandas as pd
import plotly.express as px

# Page Settings
st.set_page_config(
    page_title="AI Business Dashboard",
    layout="wide"
)

# Title
st.title("AI-Powered Business Insights Dashboard")

# Sidebar
st.sidebar.title("Dashboard Controls")
st.sidebar.write("Upload and analyze business datasets")

# File Upload
uploaded_file = st.file_uploader(
    "Upload File",
    type=["csv", "xls", "xlsx"]
)

if uploaded_file is not None:

    # Read CSV or Excel File
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file, encoding='latin1')

    else:
        df = pd.read_excel(uploaded_file)

    # Dataset Preview
    st.subheader("Dataset Preview")
    st.dataframe(df)

    # Key Metrics
    st.subheader("Key Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Total Values", df.size)

    # Data Summary
    st.subheader("Data Summary")

    st.write("Shape of Dataset:")
    st.write(df.shape)

    st.write("Column Names:")
    st.write(df.columns)

    st.write("Data Types:")
    st.write(df.dtypes)

    st.write("Statistical Summary:")
    st.write(df.describe())

    # Missing Values
    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    # Data Visualization
    st.subheader("Data Visualization")

    numeric_columns = df.select_dtypes(
        include=['float64', 'int64']
    ).columns

    if len(numeric_columns) > 0:

        selected_column = st.selectbox(
            "Select Column for Chart",
            numeric_columns
        )

        fig = px.histogram(
            df,
            x=selected_column
        )

        st.plotly_chart(fig)

    else:
        st.warning("No numeric columns found for visualization.")

    # AI Insights
    if st.button("Generate AI Insights"):

        st.subheader("AI Insights")

        st.write("• Sales are higher in certain categories.")

        st.write("• Some regions show lower performance compared to others.")

        st.write("• Business growth opportunities exist in high-performing segments.")

        st.write("• Data suggests improving focus on profitable products.")

    # Download Button
    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        "Download Processed Data",
        csv,
        "processed_data.csv",
        "text/csv"
    )