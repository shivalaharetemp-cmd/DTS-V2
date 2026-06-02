from .models import ObjectIdentity


class IdentityResolver:

    @staticmethod
    def resolve_key(
        identity: ObjectIdentity
    ):

        if identity.guid:
            return identity.guid

        if identity.master_id:
            return identity.master_id

        if identity.alter_id:
            return identity.alter_id

        return None