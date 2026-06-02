from django.utils import timezone

from agents.repository import (
    AgentRepository
)


class AgentService:

    @staticmethod
    async def register(payload):

        agent = await (
            AgentRepository.get_by_agent_id(
                payload["agent_id"]
            )
        )

        if agent:
            return agent

        return await (
            AgentRepository.create(
                agent_id=payload["agent_id"],
                hostname=payload["hostname"],
                machine_fingerprint=payload[
                    "machine_fingerprint"
                ],
            )
        )