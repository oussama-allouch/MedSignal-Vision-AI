import pytest
from httpx import ASGITransport, AsyncClient

from backend.app.main import app


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.mark.anyio
async def test_health_returns_service_metadata() -> None:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "MedSignal Vision AI",
        "version": "0.1.0",
    }


@pytest.mark.anyio
async def test_openapi_describes_health_endpoint() -> None:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/openapi.json")
        docs = await client.get("/docs")

    assert response.status_code == 200
    assert "/api/v1/health" in response.json()["paths"]
    assert docs.status_code == 200
