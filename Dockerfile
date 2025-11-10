FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy locust files
COPY locustfile.py .

# Expose Locust web UI port
EXPOSE 8089

# Run Locust
ENTRYPOINT ["locust", "-f", "locustfile.py"]