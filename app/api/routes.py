from fastapi import APIRouter
from app.api.v1.endpoints import responses, health

router = APIRouter()
router.include_router(health.router)
router.include_router(responses.router, prefix="/v1/agent", tags=["agent", "execution"])
