# WordPress Theme Generator - Cloud Run Deployment
FROM python:3.11-slim

WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Set environment
ENV PYTHONUNBUFFERED=1
ENV PORT=8080
ENV ADK_RUNNER_TYPE=cloud

# Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8080/health')"

# Run server
CMD ["python", "-m", "uvicorn", "runner.main:app", "--host", "0.0.0.0", "--port", "8080"]
