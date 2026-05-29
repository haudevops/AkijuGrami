from ai_core import GeminiEngine, GroqEngine, FallbackEngine
from config import get_config
from config.database import db
from config.logger import get_logger

logger = get_logger(__name__)
config = get_config()


class ChatbotAI:
    def __init__(self):
        gemini = GeminiEngine(
            api_key=config.GEMINI_API_KEY,
            model_name=config.GEMINI_MODEL,
        )
        groq = GroqEngine(
            api_key=config.GROQ_API_KEY,
            model_name=config.GROQ_MODEL,
        )
        self.ai = FallbackEngine(gemini=gemini, groq=groq)
        self.db = db

    def process_message(self, user_id: str, user_message: str) -> str:
        try:
            history = self.db.get_conversation_history(user_id, limit=5)
            response, provider = self.ai.chat(user_message, history=history)
            self.db.save_conversation(user_id, user_message, response)
            logger.debug(f"[{provider.upper()}] {user_id}: {user_message[:50]}")
            return response
        except ValueError as e:
            logger.error(f"Config error: {e}")
            return "⚠️ Bot chưa được cấu hình API key. Liên hệ admin."
        except Exception as e:
            logger.error(f"Both AI engines failed for {user_id}: {e}")
            return "Xin lỗi, cả hai AI đang gặp sự cố. Vui lòng thử lại sau!"

    def learn(self, keyword: str, response: str):
        try:
            self.db.add_knowledge(keyword, response)
            logger.info(f"Learned: {keyword}")
        except Exception as e:
            logger.error(f"Learn error: {e}")

    def get_conversation_history(self, user_id: str, limit: int = 5) -> list:
        return self.db.get_conversation_history(user_id, limit)


chatbot = ChatbotAI()
