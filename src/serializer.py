import json
from src.models import Msg, Rule

class Serializer:
    # -----------------------------------
    # CONSTRUCTOR
    # -----------------------------------
    def __init__(self, parsed_messages: list[Msg], severity_rules: list[Rule], category_rules: list[Rule]):
        """
        Initialize the serializer. Prepares list of Msg into a verbose ordered list of items.
        """
        self.data = self._prepare(parsed_messages, severity_rules, category_rules)
        self.json_data = self._format(self.data)
    
    # -----------------------------------
    # PRIVATE METHODS
    # -----------------------------------
    def _prepare(self, parsed_messages: list[Msg], severity_rules: list[Rule], category_rules: list[Rule]) -> dict[str, list[Msg]]:
        data = {}

        for severity in sorted(severity_rules, key=lambda r: r.priority):
            data[severity.name] = []

        messages = sorted(parsed_messages, key=lambda msg: min(c.priority for c in msg.categories))
        for msg in messages:
            if msg.severity.name not in data: data[msg.severity.name] = []
            data[msg.severity.name].append(msg)

        return data

    def _format(self, data: dict[str, list[Msg]]) -> str:
        result = {}
        for severity in data:
            result[severity] = []
            for msg in data[severity]:
                result[severity].append({
                    "text": msg.text,
                    "categories": [category.name for category in msg.categories]
                })
        
        return json.dumps(result, indent=4)

    # -----------------------------------
    # PUBLIC METHODS
    # -----------------------------------
    def get_json(self) -> str:
        return self.json_data

    def get_raw(self) -> dict[str, list[Msg]]:
        return self.data