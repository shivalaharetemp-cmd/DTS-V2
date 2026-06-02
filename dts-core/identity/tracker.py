from .models import ObjectIdentity


class IdentityTracker:

    def get_latest_alter_id(
        self,
        identity: ObjectIdentity
    ):
        return identity.alter_id