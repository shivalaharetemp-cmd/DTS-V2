from pydantic import Field
from pydantic_settings import BaseSettings


class AgentSettings(BaseSettings):

    server_url: str = Field(
        default="ws://localhost:8000/ws/agent/"
    )

    reconnect_interval: int = Field(
        default=5
    )

    heartbeat_interval: int = Field(
        default=30
    )

    tally_host: str = Field(
        default="localhost"
    )

    tally_port: int = Field(
        default=9000
    )

    log_level: str = Field(
        default="INFO"
    )

    class Config:
        env_file = ".env"