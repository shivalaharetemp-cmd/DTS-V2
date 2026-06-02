from .models import ObjectIdentity


def validate_identity(
    identity: ObjectIdentity
) -> bool:

    return any([
        identity.guid,
        identity.master_id,
        identity.alter_id
    ])