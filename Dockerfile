# Use a lightweight Python base image.
FROM python:3.12-slim

# Configure the Python environment.
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory.
WORKDIR /app

# Install the scanner's runtime dependency.
RUN pip install --no-cache-dir boto3

# Copy application files.
COPY src/ ./src/
COPY simulated-resources/ ./simulated-resources/

# Create a non-root user.
RUN useradd --create-home scanner \
    && mkdir -p /app/reports \
    && chown -R scanner:scanner /app

# Run with restricted privileges.
USER scanner

# Execute the security scanner.
CMD ["python", "src/security_audit.py"]