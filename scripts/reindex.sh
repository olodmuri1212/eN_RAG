#!/bin/bash
set -e

echo "Starting re-index pipeline..."

docker compose exec api python -m ingestion.pipeline \
  --data-dir /app/data/html \
  --output-dir /app/data/processed

echo "Restarting API to reload BM25 index..."
docker compose restart api

echo "Re-index complete."
