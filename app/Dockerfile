FROM python:3.12-slim

WORKDIR /app

# Copy the Python app
COPY app.py .

# Install Flask
RUN pip install --no-cache-dir flask

# Expose port
EXPOSE 8080

# Start the Python app
CMD ["python", "app.py"]
