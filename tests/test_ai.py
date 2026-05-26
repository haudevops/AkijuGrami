import unittest
from unittest.mock import MagicMock, patch
from config.database import Database


class TestGeminiEngine(unittest.TestCase):
    """Test GeminiEngine — Gemini API calls are mocked"""

    def setUp(self):
        patcher = patch("ai_core.genai.Client")
        self.mock_client_cls = patcher.start()
        self.addCleanup(patcher.stop)

        from ai_core import GeminiEngine
        self.engine = GeminiEngine(api_key="test-key", model_name="gemini-2.0-flash")

    def _make_chat_response(self, text: str):
        mock_response = MagicMock()
        mock_response.text = text
        mock_chat = MagicMock()
        mock_chat.send_message.return_value = mock_response
        self.mock_client_cls.return_value.chats.create.return_value = mock_chat
        return mock_chat

    def test_chat_returns_string(self):
        """chat() phải trả về chuỗi không rỗng."""
        self._make_chat_response("Xin chào! Tôi có thể giúp gì cho bạn?")
        result = self.engine.chat("Xin chào")
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)

    def test_chat_with_history(self):
        """chat() phải truyền history vào Gemini đúng định dạng."""
        self._make_chat_response("Tôi nhớ bạn đã hỏi về Python.")
        history = [
            ("Python là gì?", "Python là ngôn ngữ lập trình.", "2026-01-01"),
        ]
        result = self.engine.chat("Nhắc lại câu hỏi trước", history=history)
        self.assertIsInstance(result, str)
        create_call = self.mock_client_cls.return_value.chats.create
        call_kwargs = create_call.call_args.kwargs
        self.assertIn("history", call_kwargs)
        self.assertEqual(len(call_kwargs["history"]), 2)  # 1 lượt = 2 Content

    def test_chat_no_history(self):
        """chat() hoạt động bình thường khi không có history."""
        self._make_chat_response("Không có lịch sử nào.")
        result = self.engine.chat("Tin nhắn đầu tiên", history=None)
        self.assertIsInstance(result, str)

    def test_missing_api_key_raises(self):
        """Khởi tạo không có API key phải raise ValueError."""
        from ai_core import GeminiEngine
        with self.assertRaises(ValueError):
            GeminiEngine(api_key="")


class TestDatabase(unittest.TestCase):
    """Test Database với SQLite in-memory"""

    def setUp(self):
        self.db = Database(db_path=":memory:")

    def test_save_and_retrieve_conversation(self):
        """Lưu và đọc lại hội thoại."""
        self.db.save_conversation("user1", "Xin chào", "Chào bạn!")
        history = self.db.get_conversation_history("user1", limit=5)
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0][0], "Xin chào")
        self.assertEqual(history[0][1], "Chào bạn!")

    def test_add_and_query_knowledge(self):
        """Thêm và truy vấn knowledge base."""
        self.db.add_knowledge("python", "Python là ngôn ngữ lập trình.")
        result = self.db.query_knowledge("python")
        self.assertIsNotNone(result)
        self.assertIn("Python", result)

    def test_empty_history(self):
        """User mới chưa có lịch sử."""
        history = self.db.get_conversation_history("new_user", limit=5)
        self.assertEqual(history, [])


if __name__ == "__main__":
    unittest.main()
