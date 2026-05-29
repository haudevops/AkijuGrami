from google import genai
from google.genai import types
from groq import Groq
from config.logger import get_logger
from typing import List, Tuple

logger = get_logger(__name__)

SYSTEM_PROMPT = (
    "Bạn là một trợ lý AI thông minh, thân thiện, "
    "luôn trả lời bằng tiếng Việt trừ khi người dùng hỏi bằng ngôn ngữ khác. "
    "Hãy trả lời ngắn gọn, rõ ràng và hữu ích."
)

GEMINI_FALLBACK_ERRORS = (
    "quota", "rate", "limit", "exhausted", "resource",
    "429", "503", "unavailable", "overloaded",
)


class GeminiEngine:
    def __init__(self, api_key: str, model_name: str = "gemini-2.0-flash"):
        if not api_key:
            raise ValueError("GEMINI_API_KEY chưa được thiết lập.")
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name
        logger.info(f"GeminiEngine ready: {model_name}")

    def chat(self, user_message: str, history: List[Tuple] = None) -> str:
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

        session = self.client.chats.create(
            model=self.model_name,
            config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
            history=gemini_history,
        )
        return session.send_message(user_message).text.strip()


class GroqEngine:
    def __init__(self, api_key: str, model_name: str = "llama-3.1-8b-instant"):
        if not api_key:
            raise ValueError("GROQ_API_KEY chưa được thiết lập.")
        self.client = Groq(api_key=api_key)
        self.model_name = model_name
        logger.info(f"GroqEngine ready: {model_name}")

    def chat(self, user_message: str, history: List[Tuple] = None) -> str:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        if history:
            for row in reversed(history):
                user_msg, bot_msg = row[0], row[1]
                messages.append({"role": "user",      "content": user_msg})
                messages.append({"role": "assistant", "content": bot_msg})
        messages.append({"role": "user", "content": user_message})

        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=messages,
        )
        return response.choices[0].message.content.strip()


class FallbackEngine:
    """Dùng Gemini trước, tự động fallback sang Groq khi Gemini lỗi/hết quota."""

    def __init__(self, gemini: GeminiEngine, groq: GroqEngine):
        self.gemini = gemini
        self.groq = groq

    def _is_quota_error(self, error: Exception) -> bool:
        msg = str(error).lower()
        return any(keyword in msg for keyword in GEMINI_FALLBACK_ERRORS)

    def chat(self, user_message: str, history: List[Tuple] = None) -> tuple[str, str]:
        """
        Returns: (response_text, provider_used)
        provider_used: "gemini" | "groq"
        """
        try:
            response = self.gemini.chat(user_message, history)
            logger.debug("Response from Gemini")
            return response, "gemini"
        except Exception as e:
            if self._is_quota_error(e):
                logger.warning(f"Gemini quota/rate error — switching to Groq: {e}")
            else:
                logger.error(f"Gemini error — switching to Groq: {e}")
            try:
                response = self.groq.chat(user_message, history)
                logger.debug("Response from Groq (fallback)")
                return response, "groq"
            except Exception as groq_err:
                logger.error(f"Groq fallback also failed: {groq_err}")
                raise


# Alias tương thích ngược
NLPEngine = GeminiEngine
