# Data Analysis Dashboard Toolkit

A local data analysis dashboard built with Python, Streamlit, Pandas, and Plotly.

## Features

- Upload CSV or Excel files
- Preview datasets
- View row, column, duplicate, and missing value counts
- See column data types
- View numeric summaries
- Filter datasets
- Build bar charts, line charts, scatter plots, and pie charts
- Export data as CSV
- Run locally or with Docker

## Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Docker

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py