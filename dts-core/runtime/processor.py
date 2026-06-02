from .context import RuntimeContext


class RuntimeProcessor:

    def process(
        self,
        context: RuntimeContext
    ) -> RuntimeContext:

        return context