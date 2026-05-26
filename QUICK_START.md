# 🚀 Quick Start Guide - AI Framework

## ⚡ 5 Phút Setup

### 1. Chuẩn Bị
```bash
cd /Users/supra/AppIOSCenter/ai_with_me
source venv/bin/activate
```

### 2. Chạy Bot Telegram
```bash
python3 run_telegram_bot.py
```

### 3. Chat trên Telegram
- Tìm bot: **@KijuGramBot**
- Gửi: `/start`
- Bắt đầu chat! 💬

### 4. (Optional) Chạy API Server
```bash
# Terminal khác
python3 run_api_server.py
```

### 5. (Optional) Test API
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id":"user1","message":"hello"}'
```

---

## 📊 Các Mode Chạy

### Mode 1: Telegram Bot Only (Recommended cho testing)
```bash
python3 run_telegram_bot.py
```
✅ Chat thời gian thực trên Telegram
✅ Lưu lịch sử cuộc trò chuyện
✅ Hỗ trợ /learn command

### Mode 2: API Server Only
```bash
python3 run_api_server.py
```
✅ REST API endpoints
✅ Integrate với apps khác
✅ Programmatic access

### Mode 3: Both (Full Stack)
```bash
# Terminal 1
python3 run_telegram_bot.py

# Terminal 2
python3 run_api_server.py
```

---

## 🎯 Telegram Commands

| Command | Usage | Example |
|---------|-------|---------|
| `/start` | Bắt đầu bot | `/start` |
| `/help` | Xem hỗ trợ | `/help` |
| `/status` | Kiểm tra trạng thái | `/status` |
| `/history` | Xem lịch sử | `/history` |
| `/learn` | Dạy bot | `/learn python Python is a language` |

---

## 🧪 Quick Tests

### Test API
```bash
source venv/bin/activate
python3 tests/test_api.py
```

### Test Framework
```bash
python3 << 'EOF'
from ai_core.chatbot import chatbot
response = chatbot.process_message("user1", "hello")
print(f"Bot: {response}")
EOF
```

### Test Database
```bash
python3 -c "
from config.database import db
db.add_knowledge('ai', 'Artificial Intelligence')
print(db.query_knowledge('ai'))
"
```

---

## 📈 Usage Patterns

### 1. Simple Chat
```
You: hello
Bot: Hello! 👋 Tôi là AI Bot...
```

### 2. Bot Learning
```
You: /learn python Python is awesome
Bot: ✅ Tôi đã học: python

You: what is python?
Bot: Python is awesome
```

### 3. View History
```
You: /history
Bot: [Shows last 5 messages]
```

---

## 🔧 Configuration

Edit `.env`:
```env
# Telegram
TELEGRAM_TOKEN=8967850556:AAEhYI-FZqc7Og2q4M4br0cD585tpWsr_n8

# API
API_PORT=5000

# Logging
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR
DEBUG=False     # True for development
```

---

## 🚨 Troubleshooting

### Bot Not Responding
1. Check internet ✓
2. Verify token: `python3 test_telegram_connection.py`
3. Check logs: `LOG_LEVEL=DEBUG python3 run_telegram_bot.py`

### Port 5000 in Use
```bash
lsof -i :5000
# Then kill the PID process
```

### Package Errors
```bash
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 📚 Next Steps

- ✅ Explore `/help` command on bot
- ✅ Use `/learn` to teach bot
- ✅ Check `/history` to view chats
- ✅ Extend AI in `ai_core/__init__.py`
- ✅ Add custom commands in `telegram_bot/__init__.py`

---

## 📞 Need Help?

Check files:
- 📖 `SETUP_GUIDE.md` - Detailed setup
- 💻 `ai_core/` - AI logic
- 🤖 `telegram_bot/` - Bot code
- 🔌 `api/` - API code
