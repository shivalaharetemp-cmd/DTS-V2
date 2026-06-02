from agents.services import (
    AgentService
)


async def handle_register_agent(
    payload
):

    agent = await AgentService.register(
        payload
    )
    print(type(agent))
    print(agent)
    return {
        "agent_id": agent.agent_id,
        "registered": True
    }