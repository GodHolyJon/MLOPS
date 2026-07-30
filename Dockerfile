FROM python:3.13-slim

# Create a non-root user
RUN adduser --disabled-password --gecos "" appuser

# Set the working directory
WORKDIR /app

# Copy requirements first for better Docker layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application files and give ownership to appuser
COPY --chown=appuser:appuser app.py .
COPY --chown=appuser:appuser cancer_model.pkl .

# Switch to the non-root user
USER appuser

# Expose the FastAPI port
EXPOSE 8000

# Start the application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]