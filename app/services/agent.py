import logging

from app.models.AgentQuery import AgentQuery

from agents import Agent, Runner

logger = logging.getLogger("agent_service")

async def execute_default_agent(item: AgentQuery):
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant",
        model="gpt-5",
        mcp_servers=[]
    )
    result = await Runner.run(agent, item.query)
    return {
        "response": result.final_output
    }
