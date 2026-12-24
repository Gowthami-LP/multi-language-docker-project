
# ================= STAGE 1: BUILDER =================

ARG PYTHON_IMAGE=python:3.13-slim

FROM ${PYTHON_IMAGE} AS builder

# Python environment configuration
ENV VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /build

# Create isolated Python environment
RUN python -m venv /opt/venv

# Copy dependencies first for Docker layer caching
COPY requirements.txt .

# Install application dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Remove pip from the virtual environment after installation
RUN pip uninstall -y pip

# Copy application source code
COPY app/ ./app/

# ================= STAGE 2: RUNTIME =================

FROM ${PYTHON_IMAGE} AS runtime

# Runtime environment configuration
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONFAULTHANDLER=1 \
    VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:$PATH" \
    HOME=/tmp \
    TMPDIR=/tmp

WORKDIR /app

# Create restricted system user and group
RUN groupadd --system --gid 10001 appgroup && \
    useradd --system --uid 10001 \
    --gid 10001 \
    --no-create-home \
    --shell /usr/sbin/nologin appuser

# Copy only installed dependencies
COPY --from=builder /opt/venv /opt/venv

# Copy application files with restricted ownership
COPY --from=builder --chown=root:root /build/app ./app

# Make application files read-only
RUN chmod -R a=rX /app /opt/venv

# Run application as non-root user
USER 10001:10001

# Application port
EXPOSE 8000

# Graceful shutdown signal
STOPSIGNAL SIGTERM

# Container health check
HEALTHCHECK --interval=30s --timeout=5s \
    --start-period=15s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)" || exit 1

# Start FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]