from .models import ValidationResult
from .registry import registry


class Validator:

    def validate(
        self,
        object_type,
        data,
    ):

        result = ValidationResult()

        rules = registry.get(
            object_type
        )

        for rule in rules:

            response = rule.validate(
                data
            )

            if response is not None:
                result.errors.append(
                    response
                )

        result.valid = (
            len(result.errors) == 0
        )

        return result