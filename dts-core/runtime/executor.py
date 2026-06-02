from .registry import registry


class RuntimeExecutor:

    def execute(
        self,
        object_type: str,
        context
    ):

        processor = registry.get(
            object_type
        )

        if processor is None:
            raise Exception(
                f"No processor registered for {object_type}"
            )

        return processor.process(
            context
        )