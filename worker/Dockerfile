# Build stage
FROM python:3.11-alpine as builder

# Install build dependencies required for psycopg2 on alpine
RUN apk add --no-cache postgresql-dev gcc python3-dev musl-dev

WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Final stage
FROM python:3.11-alpine

# Install libpq, required by psycopg2 in the final image
RUN apk add --no-cache libpq

# Create non-root user
RUN adduser -D -g '' taskuser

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
CMD ["python", "-u", "src/worker.py"]
