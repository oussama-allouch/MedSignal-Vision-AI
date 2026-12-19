from fastapi import APIRouter, Request

from backend.app.schemas.health import HealthResponse

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=HealthResponse)
def health(request: Request) -> HealthResponse:
    """Report whether the API is responding."""
    return HealthResponse(service=request.app.title, version=request.app.version)
