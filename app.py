#fisrt we need to import our tools and packages

import streamlit as st
import pandas as pd

#make sure that we have the proper data being displayed and analyzied
from src.data_loader import load_uploaded_file, load_sample_data
from src.analysis import (
    get_dataset_summary,
    get_missing_values,
    get_numeric_summary,
    filter_dataframe,
)
from src.charts import (
    create_bar_chart,
    create_line_chart,
    create_scatter_plot,
    create_pie_chart,
)

st.set_page_config(
    page_title="Data Dashboard Toolkit",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Analysis Dashboard & Toolkit")
st.write(
    "Upload a CSV or Excel file, explore the data, filter it, "
    "view summaries, and create simple charts."
)

with st.sidebar:
    st.header("Data Source")

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel file",
        type=["csv", "xlsx"]
    )

    use_sample = st.checkbox("Use sample data instead")

if uploaded_file:
    df = load_uploaded_file(uploaded_file)
elif use_sample:
    df = load_sample_data()
else:
    st.info("Upload a file or select sample data to begin.")
    st.stop()

st.sidebar.success("Data loaded successfully.")

st.subheader("Dataset Preview")
st.dataframe(df.head(100), use_container_width=True)

st.divider()

summary = get_dataset_summary(df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Rows", summary["rows"])
col2.metric("Columns", summary["columns"])
col3.metric("Duplicate Rows", summary["duplicates"])
col4.metric("Missing Cells", summary["missing_cells"])

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(
    ["Overview", "Filtering", "Charts", "Export"]
)

with tab1:
    st.subheader("Column Info")

    column_info = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str),
        "Non-Null Count": df.notnull().sum().values,
        "Null Count": df.isnull().sum().values,
    })

    st.dataframe(column_info, use_container_width=True)

    st.subheader("Missing Values")
    st.dataframe(get_missing_values(df), use_container_width=True)

    st.subheader("Numeric Summary")
    numeric_summary = get_numeric_summary(df)

    if numeric_summary.empty:
        st.warning("No numeric columns found.")
    else:
        st.dataframe(numeric_summary, use_container_width=True)

with tab2:
    st.subheader("Filter Dataset")

    filtered_df = filter_dataframe(df)

    st.write(f"Filtered rows: {len(filtered_df)}")
    st.dataframe(filtered_df, use_container_width=True)

with tab3:
    st.subheader("Chart Builder")

    chart_type = st.selectbox(
        "Choose chart type",
        ["Bar Chart", "Line Chart", "Scatter Plot", "Pie Chart"]
    )

    columns = df.columns.tolist()
    numeric_columns = df.select_dtypes(include="number").columns.tolist()

    if chart_type == "Bar Chart":
        x_col = st.selectbox("X-axis", columns)
        y_col = st.selectbox("Y-axis", numeric_columns)

        if x_col and y_col:
            fig = create_bar_chart(df, x_col, y_col)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Line Chart":
        x_col = st.selectbox("X-axis", columns)
        y_col = st.selectbox("Y-axis", numeric_columns)

        if x_col and y_col:
            fig = create_line_chart(df, x_col, y_col)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Scatter Plot":
        x_col = st.selectbox("X-axis", numeric_columns)
        y_col = st.selectbox("Y-axis", numeric_columns)

        if x_col and y_col:
            fig = create_scatter_plot(df, x_col, y_col)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Pie Chart":
        names_col = st.selectbox("Category column", columns)
        values_col = st.selectbox("Value column", numeric_columns)

        if names_col and values_col:
            fig = create_pie_chart(df, names_col, values_col)
            st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.subheader("Export Cleaned Data")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download dataset as CSV",
        data=csv_data,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )