import os
from dotenv import load_dotenv
import logging
from pathlib import Path

load_dotenv()

class Config:
    """Base Configuration"""
    
    # Telegram
    TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")
    TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

    # Zalo Bot Manager
    ZALO_BOT_TOKEN = os.getenv("ZALO_BOT_TOKEN", "")
    ZALO_BOT_SECRET = os.getenv("ZALO_BOT_SECRET", "")
    ZALO_WEBHOOK_HOST = os.getenv("ZALO_WEBHOOK_HOST", "0.0.0.0")
    ZALO_WEBHOOK_PORT = int(os.getenv("ZALO_WEBHOOK_PORT", 5002))

    # AI Settings
    AI_MODEL = os.getenv("AI_MODEL", "gemini")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL = os.getenv("GROQ_MODEL", "llama3-8b-8192")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # Database
    BASE_DIR = Path(__file__).resolve().parent.parent
    DATA_DIR = BASE_DIR / "data"
    DB_PATH = os.getenv("DB_PATH", str(DATA_DIR / "ao_memory.db"))
    
    # API
    API_HOST = os.getenv("API_HOST", "localhost")
    API_PORT = int(os.getenv("API_PORT", 5000))
    
    @staticmethod
    def init_directories():
        """Tạo các thư mục cần thiết"""
        for directory in [Config.DATA_DIR]:
            directory.mkdir(parents=True, exist_ok=True)

class DevelopmentConfig(Config):
    """Development Configuration"""
    DEBUG = True
    LOG_LEVEL = "DEBUG"

class ProductionConfig(Config):
    """Production Configuration"""
    DEBUG = False
    LOG_LEVEL = "WARNING"

def get_config():
    """Lấy configuration dựa trên environment"""
    env = os.getenv("ENVIRONMENT", "development")
    if env == "production":
        return ProductionConfig()
    return DevelopmentConfig()

# Initialize directories
Config.init_directories()
