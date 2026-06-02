from .models import SyncState


class SyncStateStore:

    def __init__(self):
        self._states = {}

    def save(
        self,
        state: SyncState
    ):
        key = (
            state.company_id,
            state.object_type
        )

        self._states[key] = state

    def get(
        self,
        company_id: str,
        object_type: str
    ):

        key = (
            company_id,
            object_type
        )

        return self._states.get(key)