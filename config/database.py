import sqlite3
from pathlib import Path
from config import get_config
from config.logger import get_logger

logger = get_logger(__name__)
config = get_config()

class Database:
    """SQLite Database Manager"""

    def __init__(self, db_path: str = None):
        self.db_path = db_path or config.DB_PATH
        # :memory: cần một connection duy nhất — mỗi lần connect() tạo DB mới
        self._conn = (
            sqlite3.connect(":memory:", check_same_thread=False)
            if self.db_path == ":memory:"
            else None
        )
        self.init_db()

    def get_connection(self):
        """Lấy database connection"""
        if self._conn is not None:
            return self._conn
        return sqlite3.connect(self.db_path)

    def init_db(self):
        """Khởi tạo cơ sở dữ liệu"""
        if self.db_path != ":memory:":
            Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Bảng lưu trữ hội thoại
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    user_message TEXT NOT NULL,
                    bot_response TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    sentiment TEXT
                )
            """)
            
            # Bảng lưu trữ knowledge
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS knowledge_base (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    keyword TEXT UNIQUE NOT NULL,
                    response TEXT NOT NULL,
                    confidence FLOAT DEFAULT 0.5,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Bảng lưu trữ người dùng
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id TEXT PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    last_name TEXT,
                    interaction_count INTEGER DEFAULT 1,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            conn.commit()
            logger.info("Database initialized successfully")
    
    def save_conversation(self, user_id: str, user_message: str, bot_response: str):
        """Lưu cuộc trò chuyện"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO conversations (user_id, user_message, bot_response)
                VALUES (?, ?, ?)
            """, (user_id, user_message, bot_response))
            conn.commit()
    
    def get_conversation_history(self, user_id: str, limit: int = 10):
        """Lấy lịch sử hội thoại"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT user_message, bot_response, timestamp 
                FROM conversations 
                WHERE user_id = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            """, (user_id, limit))
            return cursor.fetchall()
    
    def add_knowledge(self, keyword: str, response: str):
        """Thêm kiến thức vào knowledge base"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR REPLACE INTO knowledge_base (keyword, response)
                VALUES (?, ?)
            """, (keyword.lower(), response))
            conn.commit()
    
    def query_knowledge(self, keyword: str):
        """Truy vấn kiến thức"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT response FROM knowledge_base 
                WHERE keyword LIKE ? 
                LIMIT 1
            """, (f"%{keyword.lower()}%",))
            result = cursor.fetchone()
            return result[0] if result else None

# Global database instance
db = Database()
