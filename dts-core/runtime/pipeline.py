from .context import RuntimeContext


class RuntimePipeline:

    def __init__(self):
        self.steps = []

    def add_step(
        self,
        step
    ):
        self.steps.append(step)

    def execute(
        self,
        context: RuntimeContext
    ):

        for step in self.steps:
            context = step(context)

        return context