# Backend Dockerfile
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend code
COPY backend/ .

# Copy run.py
COPY run.py .

# Expose port
EXPOSE 5000

# Run the application
CMD ["python", "run.py"]