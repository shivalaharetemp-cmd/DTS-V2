class ReportRegistry:

    def __init__(self):
        self._reports = {}

    def register(
        self,
        report_name,
        builder
    ):
        self._reports[
            report_name.upper()
        ] = builder

    def get(
        self,
        report_name
    ):
        return self._reports.get(
            report_name.upper()
        )


registry = ReportRegistry()