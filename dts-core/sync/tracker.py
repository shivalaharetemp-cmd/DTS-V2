from .models import SyncState


class SyncTracker:

    def get_last_alter_id(
        self,
        state: SyncState
    ):
        return state.last_alter_id

    def update_alter_id(
        self,
        state: SyncState,
        alter_id: str
    ):
        state.last_alter_id = alter_id