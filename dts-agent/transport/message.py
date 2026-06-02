from .models import (
    TransportMessage
)


def create_message(
    message_type: str,
    payload: dict
):

    return TransportMessage(
        message_type=message_type,
        payload=payload
    )