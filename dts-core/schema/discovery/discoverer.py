from lxml import etree

from schema.models import (
    RuntimeSchema,
    SchemaField,
)

from schema.types import (
    FieldType,
)


class SchemaDiscoverer:

    def discover(
        self,
        xml_string: str,
        object_type: str,
    ) -> RuntimeSchema:

        root = etree.fromstring(
            xml_string.encode()
        )

        fields = []

        for elem in root.iter():

            if len(elem) == 0:

                fields.append(
                    SchemaField(
                        name=elem.tag,
                        field_type=FieldType.STRING,
                    )
                )

        return RuntimeSchema(
            object_type=object_type,
            fields=fields,
        )