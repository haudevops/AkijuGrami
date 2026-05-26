# 🤖 AI Framework - Complete Setup Guide

## ✅ Hoàn thành Setup

Framework AI NLP Chatbot của bạn đã được thiết lập đầy đủ với:

- ✅ **NLP Engine** - Xử lý ngôn ngữ tự nhiên thông minh
- ✅ **Chatbot AI** - Trả lời và học hỏi từ hội thoại
- ✅ **Telegram Bot** - Tích hợp bot Telegram
- ✅ **REST API** - API server cho integration
- ✅ **Database** - SQLite cho lưu trữ
- ✅ **Tests** - Unit tests và API tests

---

## 🚀 Cách Chạy

### 1️⃣ **Chạy Telegram Bot**
```bash
source venv/bin/activate
python3 run_telegram_bot.py
```

**Lệnh Telegram Bot:**
- `/start` - Bắt đầu
- `/help` - Xem hỗ trợ
- `/history` - Xem lịch sử chat
- `/learn <keyword> <response>` - Dạy bot
- `/status` - Kiểm tra trạng thái
- `(text bình thường)` - Chat với bot

### 2️⃣ **Chạy REST API Server**
```bash
source venv/bin/activate
python3 run_api_server.py
```
API chạy trên: `http://localhost:5000`

**API Endpoints:**
```bash
# Health check
curl http://localhost:5000/api/health

# Chat
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id":"user1","message":"hello"}'

# Get history
curl http://localhost:5000/api/history?user_id=user1

# Learn
curl -X POST http://localhost:5000/api/learn \
  -H "Content-Type: application/json" \
  -d '{"keyword":"python","response":"Python is awesome"}'
```

### 3️⃣ **Chạy Tests**
```bash
source venv/bin/activate
python3 tests/test_api.py
python3 -m pytest tests/
```

### 4️⃣ **Chạy Script Tự Động**
```bash
./start.sh
```
(Chọn menu để chạy Bot, API, hoặc Tests)

---

## 📁 Project Structure

```
ai_with_me/
├── config/                      # Cấu hình
│   ├── __init__.py             # Config manager
│   ├── logger.py               # Logging system
│   └── database.py             # Database manager
│
├── ai_core/                     # Lõi AI
│   ├── __init__.py             # NLP Engine
│   └── chatbot.py              # Chatbot logic
│
├── telegram_bot/                # Telegram Bot
│   └── __init__.py             # Bot handler
│
├── api/                         # REST API
│   └── __init__.py             # Flask app
│
├── data/                        # Data & Database
│   └── ai_memory.db            # SQLite database
│
├── tests/                       # Unit tests
│   ├── test_ai.py
│   └── test_api.py
│
├── .env                         # Environment variables
├── requirements.txt             # Dependencies
├── run_telegram_bot.py          # Bot entry point
├── run_api_server.py            # API entry point
├── start.sh                     # Quick start script
└── README.md                    # This file
```

---

## 🧠 Core Features

### NLP Engine (`ai_core/__init__.py`)
- Phát hiện intent (greeting, help, farewell, name, time)
- Trích xuất keywords
- Tạo response từ template
- Hỗ trợ Tiếng Việt & Tiếng Anh

### Chatbot (`ai_core/chatbot.py`)
- Xử lý tin nhắn người dùng
- Gọi NLP Engine để phát hiện intent
- Kiểm tra Knowledge Base
- Lưu cuộc trò chuyện
- Hỗ trợ learning (thêm kiến thức mới)

### Database (`config/database.py`)
- SQLite database để lưu trữ:
  - **conversations**: Lịch sử chat
  - **knowledge_base**: Kiến thức đã học
  - **users**: Thông tin người dùng
- Các phương thức: save, query, learn

---

## 📝 Configuration

File `.env`:
```env
TELEGRAM_TOKEN=8967850556:AAEhYI-FZqc7Og2q4M4br0cD585tpWsr_n8
TELEGRAM_CHAT_ID=
AI_MODEL=spacy
LOG_LEVEL=INFO
DEBUG=False
API_HOST=localhost
API_PORT=5000
DB_PATH=./data/ai_memory.db
```

---

## 🔌 Integration Examples

### Python SDK
```python
from ai_core.chatbot import chatbot

# Chat
response = chatbot.process_message("user123", "hello")
print(response)

# Learn
chatbot.learn("python", "Python is a programming language")

# Get history
history = chatbot.get_conversation_history("user123")
```

### API Integration
```python
import requests

# Chat via API
response = requests.post('http://localhost:5000/api/chat', json={
    'user_id': 'user1',
    'message': 'hello'
})
print(response.json())
```

### Telegram Integration
```python
from telegram_bot import telegram_bot

# Bot has built-in integration
# Just send message to bot on Telegram
```

---

## 🚀 Deployment

### Docker (Coming Soon)
```dockerfile
FROM python:3.14
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python3", "run_telegram_bot.py"]
```

### Systemd Service (Linux)
```ini
[Unit]
Description=AI Chatbot Bot
After=network.target

[Service]
Type=simple
User=ai
WorkingDirectory=/home/ai/ai_with_me
ExecStart=/home/ai/ai_with_me/venv/bin/python3 run_telegram_bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### Environment Setup
```bash
# Production
export ENVIRONMENT=production
export LOG_LEVEL=WARNING
export DEBUG=False

# Development
export ENVIRONMENT=development
export LOG_LEVEL=DEBUG
export DEBUG=True
```

---

## 📚 Extending the Framework

### Add Custom Intent
```python
# In ai_core/__init__.py
def _load_intents(self):
    return {
        # ... existing intents ...
        "custom": [
            r".*\b(pattern1|pattern2)\b.*",
        ]
    }

def _load_responses(self):
    return {
        # ... existing responses ...
        "custom": [
            "Custom response 1",
            "Custom response 2",
        ]
    }
```

### Add Custom Command
```python
# In telegram_bot/__init__.py
async def custom_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /custom command"""
    await update.message.reply_text("Custom response")

# In setup_handlers():
self.app.add_handler(CommandHandler("custom", self.custom_command))
```

### Add New API Endpoint
```python
# In api/__init__.py
@app.route('/api/custom', methods=['POST'])
def custom_endpoint():
    # Your logic
    return jsonify({"result": "success"}), 200
```

---

## 🐛 Troubleshooting

### Virtual Environment Error
```bash
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Database Error
```bash
rm -f data/ai_memory.db
python3 -c "from config.database import db"
```

### Telegram Bot Not Responding
1. Check token in `.env`
2. Verify internet connection
3. Check logs: `DEBUG=True python3 run_telegram_bot.py`

### API Server Port Already in Use
```bash
# Change port in .env
API_PORT=5001

# Or kill process using port
lsof -i :5000
kill -9 <PID>
```

---

## 📞 Support

- 📖 Xem code comments cho chi tiết
- 🔍 Check logs: `LOG_LEVEL=DEBUG`
- 📝 Modify config trong `.env`
- 🧪 Run tests: `python3 tests/test_api.py`

---

## 📄 License

Open source - Sử dụng tự do cho mục đích của bạn!

---

**Version**: 1.0.0 | **Python**: 3.14.4 | **Created**: 2026-05-26
