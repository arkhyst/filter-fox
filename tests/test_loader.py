import unittest, os
from src.loader import Loader

class TestLoader(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        fixtures_dir = os.path.join(os.path.dirname(__file__), "fixtures")
        cls.valid_messages = os.path.join(fixtures_dir, "valid_messages.json")
        cls.invalid_messages = os.path.join(fixtures_dir, "invalid_messages.json")
        cls.invalid_messages_array = os.path.join(fixtures_dir, "invalid_messages_array.json")
        cls.invalid_json = os.path.join(fixtures_dir, "invalid_json.json")
        cls.test_rules = os.path.join(fixtures_dir, "test_rules.toml")
    
    def test_load_valid_messages(self):
        loader = Loader(self.valid_messages, self.test_rules, self.test_rules)
        messages = loader.get_messages()
        
        self.assertIsInstance(messages, list)
        self.assertEqual(len(messages), 10)
        self.assertIn("User cannot login after password reset", messages)
        self.assertTrue(all(isinstance(msg, str) for msg in messages))
    
    def test_load_rules(self):
        loader = Loader(self.valid_messages, self.test_rules, self.test_rules)
        severity_rules = loader.get_severity_rules()
        category_rules = loader.get_category_rules()
        
        self.assertIsInstance(severity_rules, list)
        self.assertIsInstance(category_rules, list)
        self.assertTrue(len(severity_rules) > 0)
        self.assertTrue(len(category_rules) > 0)
        self.assertTrue(all(hasattr(r, 'name') for r in severity_rules))
        self.assertTrue(all(hasattr(r, 'priority') for r in category_rules))
    
    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            Loader("nonexistent.json", self.test_rules, self.test_rules)
    
    def test_invalid_format(self):
        with self.assertRaises(ValueError):
            Loader(self.invalid_messages, self.test_rules, self.test_rules)
    
    def test_invalid_json(self):
        with self.assertRaises(ValueError):
            Loader(self.invalid_json, self.test_rules, self.test_rules)
    
    def test_invalid_messages_array(self):
        with self.assertRaises(ValueError):
            Loader(self.invalid_messages_array, self.test_rules, self.test_rules)
    
    def test_cached_data(self):
        loader = Loader(self.valid_messages, self.test_rules, self.test_rules)
        messages1 = loader.get_messages()
        messages2 = loader.get_messages()
        
        self.assertIs(messages1, messages2)


if __name__ == "__main__":
    unittest.main()
