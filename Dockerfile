# Stage 1: Builder
FROM python:3.9-slim-bookworm AS builder

WORKDIR /tmp/app_build

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends build-essential gcc && rm -rf /var/lib/apt/lists/*

# Copy requirements and install them
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir /tmp/app_build/wheels -r requirements.txt

# Stage 2: Runner
FROM python:3.9-slim-bookworm AS runner

WORKDIR /app
ENV DOCKER_ENV=true

# Create a non-root user
RUN adduser --system --group appuser

# Create a writable directory for the application and database as root and set ownership
RUN mkdir /app/data && chown appuser:appuser /app/data

# Switch to non-root user
# Install dependencies as root
# Copy only necessary files from builder
COPY --from=builder /tmp/app_build/wheels /wheels
COPY --from=builder /tmp/app_build/requirements.txt .

# Install dependencies as root
RUN pip install --no-cache-dir --no-index --find-links /wheels -r requirements.txt

# Switch to non-root user
USER appuser

# Copy the application code
COPY . .


# Expose the port Flask runs on
EXPOSE 5000

# Command to run the application
CMD ["python3", "app.py"]
