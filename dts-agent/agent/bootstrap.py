from .identity import (
    AgentIdentity
)

def bootstrap_identity():

    identity = (
        AgentIdentity.load()
    )

    if identity:
        return identity

    identity = (
        AgentIdentity.create()
    )

    AgentIdentity.save(
        identity
    )

    return identity