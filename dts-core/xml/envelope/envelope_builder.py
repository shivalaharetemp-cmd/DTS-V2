from lxml import etree


class EnvelopeBuilder:

    def create(
        self,
        header: dict,
        body: dict,
    ):

        envelope = etree.Element(
            "ENVELOPE"
        )

        return envelope