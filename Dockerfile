FROM python:3.14-slim

WORKDIR /app

# Create a non-root user for better security.
RUN useradd --create-home appuser

# Copy requirements first so Docker can cache installed packages.
COPY requirements.txt .

# Install Python packages.
RUN python -m pip install --no-cache-dir --upgrade pip setuptools wheel \
    && python -m pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project into the container.
COPY . .

# Give the non-root user ownership of the app files.
RUN chown -R appuser:appuser /app

# Run the application as the non-root user.
USER appuser

# Streamlit's default port.
EXPOSE 8501

# Check whether the Streamlit server is responding.
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health')" || exit 1

# Start the Streamlit application.
CMD ["python", "-m", "streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]