from asgiref.sync import sync_to_async
from agents.models import Agent


class AgentRepository:

    @staticmethod
    @sync_to_async
    def get_by_agent_id(
        agent_id
    ):

        try:

            return Agent.objects.get(
                agent_id=agent_id
            )

        except Agent.DoesNotExist:

            return None

    @staticmethod
    @sync_to_async
    def create(
        **kwargs
    ):

        return Agent.objects.create(
            **kwargs
        )

    @staticmethod
    def save(
        agent
    ):

        agent.save()

        return agent