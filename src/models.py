from dataclasses import dataclass

@dataclass
class Rule:
    name: str
    priority: int
    keywords: list[str]
    keywords_sensitive: list[str]
    keywords_substring: list[str]

DEFAULT_RULE = Rule(name="unknown", priority=99, keywords=[], keywords_sensitive=[], keywords_substring=[])

@dataclass
class Msg:
    text: str
    severity: Rule
    categories: list[Rule]