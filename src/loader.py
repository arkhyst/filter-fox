import tomllib, json
from src.models import Rule

class Loader:
    # -----------------------------------
    # CONSTRUCTOR
    # -----------------------------------
    def __init__(self, messages_file: str, severity_rules_file: str, category_rules_file: str):
        """
        Initialize the loader. Loads rules files and messages file. Parses rules files into Rule objects.
        """
        self.messages = self._load_messages(messages_file)
        self.severity_rules = self._load_rules("severity", severity_rules_file)
        self.category_rules = self._load_rules("category", category_rules_file)

    # -----------------------------------
    # PRIVATE METHODS
    # -----------------------------------
    def _load_messages(self, file: str) -> list[str]:
        with open(file, "r") as f:
            data = json.load(f)
            if "messages" not in data \
            or not isinstance(data["messages"], list) \
            or not all(isinstance(msg, str) for msg in data["messages"]):
                raise ValueError(f"Invalid format in {file}: Expected {{'messages': [str, ...]}}")

            return data["messages"]
    
    def _load_rules(self, param: str, file: str) -> list[Rule]:
        with open(file, "rb") as f:
            data = tomllib.load(f)
            if param not in data:
                raise ValueError(f"Missing '{param}' key in {file}")
            
            rules = []
            for rule in data[param]:
                rules.append(Rule(
                    name=rule.get("name", "unknown"),
                    priority=rule.get("priority", 99),
                    keywords=rule.get("keywords", []),
                    keywords_sensitive=rule.get("keywords_sensitive", []),
                    keywords_substring=rule.get("keywords_substring", [])
                ))

            return rules

    # -----------------------------------
    # PUBLIC METHODS
    # -----------------------------------
    def get_messages(self) -> list[str]:
        return self.messages

    def get_severity_rules(self) -> list[Rule]:
        return self.severity_rules

    def get_category_rules(self) -> list[Rule]:
        return self.category_rules
