from fastapi import APIRouter

from app.models.AgentQuery import AgentQuery
from app.services.agent import execute_default_agent

router = APIRouter()

@router.post("/responses")
async def create_default_agent_response(item: AgentQuery):
    return await execute_default_agent(item)
