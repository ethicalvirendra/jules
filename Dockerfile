# Use the official Python slim image
FROM python:3.12-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PORT=8080

# Create and set the working directory
WORKDIR /app

# Copy the requirements file first to leverage Docker cache
COPY backend/requirements.txt /app/backend/requirements.txt

# Install dependencies
RUN pip install --no-cache-dir -r /app/backend/requirements.txt

# Copy the rest of the application
COPY backend/ /app/backend/
COPY frontend/ /app/frontend/

# Expose the port (Cloud Run sets the PORT env var, defaults to 8080)
EXPOSE 8080

# Command to run the application using Uvicorn
CMD ["sh", "-c", "uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8080}"]
