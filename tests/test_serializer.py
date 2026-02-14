import unittest, os, json
from src.loader import Loader
from src.engine import Engine
from src.serializer import Serializer
from src.models import Msg, Rule


class TestSerializer(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        fixtures_dir = os.path.join(os.path.dirname(__file__), "fixtures")
        messages_file = os.path.join(fixtures_dir, "valid_messages.json")
        severity_file = os.path.join(fixtures_dir, "test_rules.toml")
        category_file = os.path.join(fixtures_dir, "test_rules.toml")
        
        loader = Loader(messages_file, severity_file, category_file)
        cls.messages = loader.get_messages()
        cls.severity_rules = loader.get_severity_rules()
        cls.category_rules = loader.get_category_rules()
        
        engine = Engine(cls.messages, cls.severity_rules, cls.category_rules)
        cls.parsed_messages = engine.get_results()
    
    def test_serializer_initialization(self):
        serializer = Serializer(self.parsed_messages, self.severity_rules, self.category_rules)
        self.assertIsNotNone(serializer)
        self.assertIsNotNone(serializer.data)
        self.assertIsNotNone(serializer.json_data)
    
    def test_get_raw_returns_dict(self):
        serializer = Serializer(self.parsed_messages, self.severity_rules, self.category_rules)
        raw = serializer.get_raw()
        
        self.assertIsInstance(raw, dict)
        self.assertTrue(all(isinstance(k, str) for k in raw.keys()))
        self.assertTrue(all(isinstance(v, list) for v in raw.values()))
    
    def test_get_json_returns_valid_json(self):
        serializer = Serializer(self.parsed_messages, self.severity_rules, self.category_rules)
        json_str = serializer.get_json()
        
        self.assertIsInstance(json_str, str)
        
        parsed = json.loads(json_str)
        self.assertIsInstance(parsed, dict)
    
    def test_json_structure(self):
        serializer = Serializer(self.parsed_messages, self.severity_rules, self.category_rules)
        parsed = json.loads(serializer.get_json())
        
        for severity in parsed:
            self.assertIsInstance(parsed[severity], list)
            for msg in parsed[severity]:
                self.assertIn("text", msg)
                self.assertIn("categories", msg)
                self.assertIsInstance(msg["text"], str)
                self.assertIsInstance(msg["categories"], list)
    
    def test_severities_ordered_by_priority(self):
        serializer = Serializer(self.parsed_messages, self.severity_rules, self.category_rules)
        raw = serializer.get_raw()
        
        severities = list(raw.keys())
        priority_map = {rule.name: rule.priority for rule in self.severity_rules}
        
        for i in range(len(severities) - 1):
            self.assertLessEqual(
                priority_map.get(severities[i], 99),
                priority_map.get(severities[i + 1], 99)
            )
    
    def test_messages_sorted_within_severity(self):
        test_messages = [
            Msg("Msg1", Rule("high", 2, [], [], []), [Rule("orders", 5, [], [], [])]),
            Msg("Msg2", Rule("high", 2, [], [], []), [Rule("system", 1, [], [], [])]),
        ]
        
        serializer = Serializer(test_messages, self.severity_rules, self.category_rules)
        raw = serializer.get_raw()
        
        high_messages = raw["high"]
        self.assertEqual(high_messages[0].text, "Msg2")
        self.assertEqual(high_messages[1].text, "Msg1")
    
    def test_empty_severity_groups_included(self):
        test_msg = [Msg("Test", Rule("critical", 1, [], [], []), [Rule("system", 1, [], [], [])])]
        
        serializer = Serializer(test_msg, self.severity_rules, self.category_rules)
        raw = serializer.get_raw()
        
        for rule in self.severity_rules:
            self.assertIn(rule.name, raw)


if __name__ == "__main__":
    unittest.main()
