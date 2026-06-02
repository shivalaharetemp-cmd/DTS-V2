from pydantic import BaseModel


class ValidationResult(BaseModel):
    valid: bool = True

    errors: list[str] = []

    warnings: list[str] = []