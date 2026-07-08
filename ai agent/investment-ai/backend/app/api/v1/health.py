import logging

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.database.session import check_database_connection
from app.schemas.health import HealthResponse

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live", response_model=HealthResponse)
async def live_health() -> HealthResponse:
    settings = get_settings()
    return HealthResponse(
        status="ok",
        service=settings.app_name,
        environment=settings.app_env,
        version=settings.app_version,
        checks={"application": "ok"},
    )


@router.get("/ready", response_model=HealthResponse)
async def ready_health() -> HealthResponse | JSONResponse:
    settings = get_settings()
    checks = {"application": "ok", "database": "ok"}

    try:
        await check_database_connection()
    except Exception:
        logger.warning("Readiness check failed: database is unavailable", exc_info=True)
        checks["database"] = "unavailable"
        payload = HealthResponse(
            status="degraded",
            service=settings.app_name,
            environment=settings.app_env,
            version=settings.app_version,
            checks=checks,
        )
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content=payload.model_dump(),
        )

    return HealthResponse(
        status="ok",
        service=settings.app_name,
        environment=settings.app_env,
        version=settings.app_version,
        checks=checks,
    )
