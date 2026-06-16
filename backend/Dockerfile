# Build stage
FROM python:3.11-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Final stage
FROM python:3.11-slim

# Create non-root user
RUN adduser --disabled-password --gecos '' taskuser

WORKDIR /app

# Copy dependencies from builder
COPY --from=builder /root/.local /home/taskuser/.local
ENV PATH=/home/taskuser/.local/bin:$PATH

# Copy source code
COPY src/ ./src/

# Set ownership
RUN chown -R taskuser:taskuser /app

# Switch to non-root user
USER taskuser

# Run application
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
