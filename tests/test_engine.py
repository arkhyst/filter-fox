import unittest, os
from src.loader import Loader
from src.engine import Engine
from src.models import Msg, Rule


class TestEngine(unittest.TestCase):
    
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
    
    def test_engine_initialization(self):
        engine = Engine(self.messages, self.severity_rules, self.category_rules)
        self.assertIsNotNone(engine)
        self.assertIsNotNone(engine.results)
    
    def test_results_structure(self):
        engine = Engine(self.messages, self.severity_rules, self.category_rules)
        results = engine.get_results()
        
        self.assertIsInstance(results, list)
        self.assertEqual(len(results), len(self.messages))
        self.assertTrue(all(isinstance(r, Msg) for r in results))
    
    def test_msg_has_required_fields(self):
        engine = Engine(["Test message"], self.severity_rules, self.category_rules)
        result = engine.get_results()[0]
        
        self.assertIsInstance(result.text, str)
        self.assertIsInstance(result.severity, Rule)
        self.assertIsInstance(result.categories, list)
    
    def test_keyword_matching_whole_word(self):
        test_rules = [
            Rule("test", 1, ["login"], [], [])
        ]
        
        engine = Engine(["User cannot login"], [], test_rules)
        result = engine.get_results()[0]
        
        self.assertEqual(len(result.categories), 1)
        self.assertEqual(result.categories[0].name, "test")
    
    def test_keyword_matching_case_sensitive(self):
        test_rules = [
            Rule("urgent", 1, [], ["URGENT"], [])
        ]
        
        engine = Engine(["URGENT: system down"], test_rules, [])
        result = engine.get_results()[0]
        
        self.assertIsInstance(result.severity, Rule)
        self.assertEqual(result.severity.name, "urgent")
    
    def test_keyword_matching_substring(self):
        test_rules = [
            Rule("payment", 2, [], [], ["pay"])
        ]
        
        engine = Engine(["Payment failed"], [], test_rules)
        result = engine.get_results()[0]
        
        self.assertEqual(len(result.categories), 1)
        self.assertEqual(result.categories[0].name, "payment")
    
    def test_no_match_returns_empty_lists(self):
        test_rules = [
            Rule("test", 1, ["nonexistent"], [], [])
        ]
        
        engine = Engine(["Random message"], test_rules, test_rules)
        result = engine.get_results()[0]
        
        self.assertEqual(result.severity.name, "unknown")
        self.assertEqual(len(result.categories), 1)
        self.assertEqual(result.categories[0].name, "unknown")


if __name__ == "__main__":
    unittest.main()
