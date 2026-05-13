"""FastAPI application factory."""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.core.config import get_settings
from backend.app.core.lifespan import lifespan
from backend.app.routes import chat, feedback, search


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    settings = get_settings()

    app = FastAPI(
        title="EnlightCloud RAG API",
        description="RAG-powered documentation assistant for docs.enlightcloud.com",
        version="1.0.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=False,
        allow_methods=["POST", "GET", "OPTIONS"],
        allow_headers=["Content-Type"],
    )

    app.include_router(chat.router)
    app.include_router(search.router)
    app.include_router(feedback.router)

    @app.get("/health")
    async def health() -> dict[str, str]:
        """Basic liveness probe."""
        return {"status": "ok"}

    # Expose Prometheus metrics at /metrics if instrumentation is available
    try:
        from prometheus_fastapi_instrumentator import Instrumentator  # type: ignore[import-untyped]
        Instrumentator().instrument(app).expose(app)
    except ImportError:
        pass  # prometheus_fastapi_instrumentator not installed — metrics endpoint unavailable

    return app


app = create_app()
