from fastapi import FastAPI

from .database import engine, Base
from .routers import items
from . import models  # Ensure models are imported so tables are created


def create_app() -> FastAPI:
    app = FastAPI(
        title="Demo Items Service",
        version="1.0.0",
        description="A simple FastAPI CRUD microservice with OpenAPI docs.",
    )

    # Create database tables on startup (simple demo approach)
    Base.metadata.create_all(bind=engine)

    app.include_router(items.router)

    @app.get("/health", tags=["system"])  # Simple health endpoint
    def health():
        return {"status": "ok"}

    return app


app = create_app()
