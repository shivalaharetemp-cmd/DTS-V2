from .models import ObjectMapping


class DynamicMapper:

    def map(
        self,
        source_data: dict,
        mapping: ObjectMapping,
    ):

        result = {}

        for field in mapping.fields:

            result[
                field.target_field
            ] = source_data.get(
                field.source_field,
                field.default_value
            )

        return result