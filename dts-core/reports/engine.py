from .registry import registry


class ReportEngine:

    def execute(
        self,
        report_name,
        request
    ):

        builder = registry.get(
            report_name
        )

        if builder is None:
            raise Exception(
                f"Unknown report: {report_name}"
            )

        return builder.build(
            request
        )