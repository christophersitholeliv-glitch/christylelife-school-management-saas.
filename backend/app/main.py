"""FastAPI application entry point."""

from fastapi import FastAPI

from app.api.v1.router import router as v1_router
from app.core.config import Settings, get_settings
from app.core.errors import register_exception_handlers
from app.core.logging import configure_logging


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create the API application with its shared foundation components."""
    app_settings = settings or get_settings()
    configure_logging(app_settings.log_level)

    application = FastAPI(title=app_settings.app_name)
    register_exception_handlers(application)
    application.include_router(v1_router, prefix="/api/v1", tags=["v1"])

    @application.get("/health", tags=["operations"])
    async def health() -> dict[str, str]:
        """Report that the API process is responsive."""
        return {"status": "ok"}

    @application.get("/ready", tags=["operations"])
    async def ready() -> dict[str, str]:
        """Report process readiness; no database connection exists in this stage."""
        return {"status": "ready"}

    return application


app = create_app()
