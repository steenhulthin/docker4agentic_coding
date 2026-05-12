# Basic Python web server - Ubuntu 24.04 LTS with Python 3.12

FROM ubuntu:24.04

WORKDIR /app

# Install Python 3.12 and required tools
RUN apt-get update && apt-get install -y \
    python3.12 \
    python3.12-venv \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Copy application files
COPY app.py .
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port
EXPOSE 8000

# Run the application
CMD ["python3.12", "app.py"]
