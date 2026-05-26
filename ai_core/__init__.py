from google import genai
from google.genai import types
from config.logger import get_logger
from typing import List, Tuple

logger = get_logger(__name__)


class GeminiEngine:
    """Google Gemini AI Engine (google-genai SDK)"""

    SYSTEM_PROMPT = (
        "Bạn là một trợ lý AI thông minh, thân thiện, "
        "luôn trả lời bằng tiếng Việt trừ khi người dùng hỏi bằng ngôn ngữ khác. "
        "Hãy trả lời ngắn gọn, rõ ràng và hữu ích."
    )

    def __init__(self, api_key: str, model_name: str = "gemini-2.0-flash"):
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY chưa được thiết lập. "
                "Vui lòng điền API key vào file .env."
            )
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name
        logger.info(f"GeminiEngine khởi tạo thành công với model: {model_name}")

    def chat(
        self,
        user_message: str,
        history: List[Tuple] = None,
    ) -> str:
        """
        Gửi tin nhắn tới Gemini và nhận phản hồi.

        Args:
            user_message: Tin nhắn từ người dùng.
            history: Lịch sử hội thoại [(user_msg, bot_msg, ...), ...]
                     theo thứ tự DESC như database trả về.

        Returns:
            Chuỗi phản hồi từ Gemini.
        """
        try:
            # Chuyển history DESC → ASC sang định dạng types.Content
            gemini_history = []
            if history:
                for row in reversed(history):
                    user_msg, bot_msg = row[0], row[1]
                    gemini_history.append(
                        types.Content(role="user", parts=[types.Part(text=user_msg)])
                    )
                    gemini_history.append(
                        types.Content(role="model", parts=[types.Part(text=bot_msg)])
                    )

            chat_session = self.client.chats.create(
                model=self.model_name,
                config=types.GenerateContentConfig(
                    system_instruction=self.SYSTEM_PROMPT,
                ),
                history=gemini_history,
            )
            response = chat_session.send_message(user_message)
            return response.text.strip()

        except Exception as e:
            logger.error(f"Lỗi gọi Gemini API: {e}")
            raise


# Alias tương thích ngược
NLPEngine = GeminiEngine
