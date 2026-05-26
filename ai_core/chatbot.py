from ai_core import GeminiEngine
from config import get_config
from config.database import db
from config.logger import get_logger

logger = get_logger(__name__)
config = get_config()


class ChatbotAI:
    """Main Chatbot AI Engine — dùng Google Gemini"""

    def __init__(self):
        self.gemini = GeminiEngine(
            api_key=config.GEMINI_API_KEY,
            model_name=config.GEMINI_MODEL,
        )
        self.db = db

    def process_message(self, user_id: str, user_message: str) -> str:
        """
        Xử lý tin nhắn từ người dùng, gọi Gemini và lưu vào ao_memory.db.

        Args:
            user_id: ID người dùng (Telegram user id).
            user_message: Nội dung tin nhắn.

        Returns:
            Phản hồi từ Gemini.
        """
        try:
            # Lấy lịch sử gần nhất để làm context (5 lượt trước)
            history = self.db.get_conversation_history(user_id, limit=5)

            # Gọi Gemini API
            response = self.gemini.chat(user_message, history=history)

            # Ghi nhận vào ao_memory.db
            self.db.save_conversation(user_id, user_message, response)

            logger.debug(
                f"User {user_id} | Msg: {user_message[:60]} | "
                f"Response: {response[:60]}"
            )
            return response

        except ValueError as e:
            # API key chưa cấu hình
            logger.error(f"Cấu hình Gemini sai: {e}")
            return (
                "⚠️ Bot chưa được cấu hình API key. "
                "Vui lòng liên hệ admin để thiết lập GEMINI_API_KEY."
            )
        except Exception as e:
            logger.error(f"Lỗi xử lý tin nhắn từ {user_id}: {e}")
            return "Xin lỗi, có lỗi xảy ra. Vui lòng thử lại sau!"

    def learn(self, keyword: str, response: str):
        """Thêm kiến thức thủ công vào knowledge base"""
        try:
            self.db.add_knowledge(keyword, response)
            logger.info(f"Learned: {keyword} -> {response}")
        except Exception as e:
            logger.error(f"Lỗi khi học: {e}")

    def get_conversation_history(self, user_id: str, limit: int = 5) -> list:
        """Lấy lịch sử hội thoại của user từ ao_memory.db"""
        return self.db.get_conversation_history(user_id, limit)


# Global chatbot instance
chatbot = ChatbotAI()
