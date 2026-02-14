import re
from src.models import Msg, Rule, DEFAULT_RULE

class Engine:
    # -----------------------------------
    # CONSTRUCTOR
    # -----------------------------------
    def __init__(self, messages: list[str], severity_rules: list[Rule], category_rules: list[Rule]):
        """
        Initialize the engine. Processes messages and creates a parsed list of Msg objects.
        """
        self.results = self._run(messages, severity_rules, category_rules)
    
    # -----------------------------------
    # PRIVATE METHODS
    # -----------------------------------
    def _run(self, messages: list[str], severity_rules: list[Rule], category_rules: list[Rule]) -> list[Msg]:
        results = []
        for msg in messages:
            results.append(self._parse_message(msg, severity_rules, category_rules))
        
        return results
    
    def _parse_message(self, msg: str, severity_rules: list[Rule], category_rules: list[Rule]) -> Msg:
        filtered_severity = self._filter_rules(msg, severity_rules)
        filtered_categories = self._filter_rules(msg, category_rules)

        severity = min(filtered_severity, key=lambda r: r.priority) if filtered_severity else DEFAULT_RULE
        categories = filtered_categories if filtered_categories else [DEFAULT_RULE]

        return Msg(msg, severity, categories)
    
    def _filter_rules(self, msg: str, rules: list[Rule]) -> list[Rule]:
        filtered = []
        for rule in rules:
            if rule.keywords and any(self._match_keyword(msg, keyword, True, False) for keyword in rule.keywords):
                filtered.append(rule)
            elif rule.keywords_sensitive and any(self._match_keyword(msg, keyword, True, True) for keyword in rule.keywords_sensitive):
                filtered.append(rule)
            elif rule.keywords_substring and any(self._match_keyword(msg, keyword, False, False) for keyword in rule.keywords_substring):
                filtered.append(rule)
        
        return filtered
    
    def _match_keyword(self, msg: str, keyword, whole_word: bool, case_sensitive: bool) -> bool:
        pattern = rf'\b{re.escape(keyword)}\b' if whole_word else re.escape(keyword)
        return bool(re.search(pattern, msg, 0 if case_sensitive else re.IGNORECASE))

    # -----------------------------------
    # PUBLIC METHODS
    # -----------------------------------
    def get_results(self) -> list[Msg]:
        return self.results