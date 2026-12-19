from fastapi import FastAPI

from backend.app.api.health import router as health_router

app = FastAPI(
    title="MedSignal Vision AI",
    version="0.1.0",
    description=(
        "Prototype académique de recherche. Non validé cliniquement. "
        "Ne pas utiliser pour le diagnostic ou les décisions thérapeutiques."
    ),
)

app.include_router(health_router, prefix="/api/v1")
