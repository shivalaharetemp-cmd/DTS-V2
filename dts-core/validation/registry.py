class ValidationRegistry:

    def __init__(self):
        self.rules = {}

    def register(
        self,
        object_type,
        rule,
    ):
        self.rules.setdefault(
            object_type.upper(),
            []
        ).append(rule)

    def get(
        self,
        object_type,
    ):
        return self.rules.get(
            object_type.upper(),
            [])


registry = ValidationRegistry()