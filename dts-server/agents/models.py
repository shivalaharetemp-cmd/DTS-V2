from django.db import models


class Agent(models.Model):

    agent_id = models.CharField(
        max_length=255,
        unique=True
    )

    machine_fingerprint = models.CharField(
        max_length=255
    )

    hostname = models.CharField(
        max_length=255
    )

    version = models.CharField(
        max_length=50
    )

    is_online = models.BooleanField(
        default=False
    )

    last_seen = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):

        return self.agent_id