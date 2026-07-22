FROM python:3.10-slim-trixie

WORKDIR /app

# Install dependencies first (to cache the Docker layer)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

EXPOSE 8000

# Default command runs the API 
# (This gets overridden by docker-compose for the worker and beat services)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
