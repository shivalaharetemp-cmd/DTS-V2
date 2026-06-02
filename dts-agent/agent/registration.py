from storage.credentials import (
    CredentialsStore
)

from .models import (
    RegistrationStatus
)


class RegistrationManager:

    def __init__(self):

        self.credentials = (
            CredentialsStore()
        )

    def is_registered(
        self,
        agent_id: str
    ):

        creds = (
            self.credentials.load()
        )

        if creds is None:

            return RegistrationStatus(
                registered=False,
                agent_id=agent_id
            )

        return RegistrationStatus(
            registered=True,
            agent_id=agent_id,
            token=creds.access_token
        )