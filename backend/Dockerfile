FROM python:3.11-slim AS base

WORKDIR /app

# System deps for torch CPU wheels
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python deps
COPY pyproject.toml ./
RUN pip install --no-cache-dir \
    fastapi \
    "uvicorn[standard]" \
    qdrant-client \
    sentence-transformers \
    rank-bm25 \
    redis \
    sse-starlette \
    structlog \
    pydantic-settings \
    httpx \
    prometheus-fastapi-instrumentator

# Copy source
COPY ingestion/ ./ingestion/
COPY backend/ ./backend/
COPY data/processed/ ./data/processed/

ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

EXPOSE 8000

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
