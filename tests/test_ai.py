import unittest
from ai_core import NLPEngine
from ai_core.chatbot import chatbot
from config.database import Database

class TestNLPEngine(unittest.TestCase):
    """Test NLP Engine"""
    
    def setUp(self):
        self.nlp = NLPEngine()
    
    def test_greeting_detection(self):
        """Test greeting intent detection"""
        intent, _ = self.nlp.detect_intent("hello")
        self.assertEqual(intent, "greeting")
    
    def test_help_detection(self):
        """Test help intent detection"""
        intent, _ = self.nlp.detect_intent("help")
        self.assertEqual(intent, "help")
    
    def test_farewell_detection(self):
        """Test farewell intent detection"""
        intent, _ = self.nlp.detect_intent("goodbye")
        self.assertEqual(intent, "farewell")
    
    def test_keyword_extraction(self):
        """Test keyword extraction"""
        keywords = self.nlp.extract_keywords("hello my name is John")
        self.assertIn("name", keywords)
        self.assertIn("john", keywords)

class TestChatbot(unittest.TestCase):
    """Test Chatbot AI"""
    
    def test_process_message(self):
        """Test message processing"""
        response = chatbot.process_message("test_user", "hello")
        self.assertIsNotNone(response)
        self.assertGreater(len(response), 0)
    
    def test_learn(self):
        """Test learning"""
        chatbot.learn("python", "Python is a programming language")
        response = chatbot.db.query_knowledge("python")
        self.assertIsNotNone(response)

if __name__ == '__main__':
    unittest.main()
