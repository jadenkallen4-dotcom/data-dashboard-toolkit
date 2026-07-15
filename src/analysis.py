import streamlit as st
import pandas as pd


def get_dataset_summary(df):
    """
    Returns high-level dataset stats.
    """

    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "duplicates": df.duplicated().sum(),
        "missing_cells": df.isnull().sum().sum(),
    }


def get_missing_values(df):
    """
    Returns missing value counts and percentages by column.
    """

    missing_count = df.isnull().sum()
    missing_percent = (missing_count / len(df)) * 100

    result = pd.DataFrame({
        "Missing Values": missing_count,
        "Missing Percent": missing_percent.round(2)
    })

    return result[result["Missing Values"] > 0]


def get_numeric_summary(df):
    """
    Returns summary statistics for numeric columns.
    """

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        return pd.DataFrame()

    return numeric_df.describe().T


def filter_dataframe(df):
    """
    Creates simple sidebar filters based on selected columns.
    """

    filtered_df = df.copy()

    columns_to_filter = st.multiselect(
        "Select columns to filter",
        df.columns.tolist()
    )

    for column in columns_to_filter:
        if pd.api.types.is_numeric_dtype(df[column]):
            min_value = float(df[column].min())
            max_value = float(df[column].max())

            selected_range = st.slider(
                f"Filter {column}",
                min_value,
                max_value,
                (min_value, max_value)
            )

            filtered_df = filtered_df[
                filtered_df[column].between(
                    selected_range[0],
                    selected_range[1]
                )
            ]

        else:
            unique_values = df[column].dropna().unique().tolist()

            selected_values = st.multiselect(
                f"Filter {column}",
                unique_values,
                default=unique_values
            )

            filtered_df = filtered_df[
                filtered_df[column].isin(selected_values)
            ]

    return filtered_df