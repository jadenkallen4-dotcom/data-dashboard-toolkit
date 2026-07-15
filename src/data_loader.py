import pandas as pd
from pathlib import Path

SAMPLE_DATA_PATH = Path("data/sample_sales.csv")


def load_uploaded_file(uploaded_file):
    """
    Loads a CSV or Excel file uploaded by the user.
    """

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        return pd.read_csv(uploaded_file)

    if file_name.endswith(".xlsx"):
        return pd.read_excel(uploaded_file)

    raise ValueError("Unsupported file type. Please upload CSV or XLSX.")


def load_sample_data():
    """
    Loads the included sample dataset.
    """

    return pd.read_csv(SAMPLE_DATA_PATH)