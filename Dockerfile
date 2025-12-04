FROM python:3.11-slim-bookworm

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    libaio1 \
    unzip && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Copy and install Oracle Instant Client
COPY oracle-client/instantclient-basic-linux.x64-*.zip /tmp/
RUN mkdir -p /opt/oracle && \
    unzip -q /tmp/instantclient-basic-linux.x64-*.zip -d /opt/oracle && \
    mv /opt/oracle/instantclient_* /opt/oracle/instantclient && \
    rm /tmp/instantclient-basic-linux.x64-*.zip

# Set Oracle environment variables
ENV LD_LIBRARY_PATH=/opt/oracle/instantclient:$LD_LIBRARY_PATH \
    ORACLE_HOME=/opt/oracle/instantclient \
    ORACLE_CLIENT_LIB_DIR=/opt/oracle/instantclient

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Copy dependency files
COPY pyproject.toml uv.lock* ./

# Install Python dependencies using uv
RUN uv venv && \
    uv pip install -r pyproject.toml

# Copy application code
COPY src/ ./src/
COPY run.py ./
COPY .env ./

# Use the virtual environment's Python
ENV PATH="/app/.venv/bin:$PATH"

# Run the application
CMD ["python", "run.py"]
