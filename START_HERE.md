# 🎯 START HERE - AI Framework Quick Reference

## ✨ What You Have

A **complete, production-ready AI NLP Chatbot** with:
- 🤖 Smart NLP engine for understanding user intent
- 💬 Telegram Bot integration (@KijuGramBot)
- 🌐 REST API for programmatic access
- 💾 SQLite database for learning & storage
- 📚 Complete documentation & examples
- ✅ Fully tested and ready to deploy

**Total Setup Time**: Already done! ✨
**Total Code**: ~500 lines (production quality)
**Total Documentation**: 2000+ lines

---

## 🚀 Run It Now (30 seconds)

### Step 1: Activate Environment
```bash
cd /Users/supra/AppIOSCenter/ai_with_me
source venv/bin/activate
```

### Step 2: Start Bot
```bash
python3 run_telegram_bot.py
```

### Step 3: Chat on Telegram
- Find: **@KijuGramBot**
- Send: `/start`
- Chat! 💬

---

## 📖 Documentation Map

| Document | Purpose | Read Time |
|----------|---------|-----------|
| **THIS FILE** | Quick reference | 2 min |
| `QUICK_START.md` | 5-minute setup | 5 min |
| `README.md` | Project overview | 3 min |
| `ARCHITECTURE.md` | System design | 10 min |
| `SETUP_GUIDE.md` | Detailed guide | 15 min |
| `DEPLOYMENT.md` | Production setup | 10 min |
| `FILES_OVERVIEW.md` | Code structure | 8 min |

---

## 🎯 What Can It Do?

### On Telegram (@KijuGramBot)
```
/start              → Welcome message
/help               → Show commands
/status             → Check if online
/history            → Last 5 messages
/learn KEY VALUE    → Teach bot: /learn python "Python is awesome"
[any text]          → Normal chat
```

### Via REST API (localhost:5000)
```bash
# Chat
POST /api/chat
{"user_id":"user1", "message":"hello"}

# History
GET /api/history?user_id=user1

# Learn
POST /api/learn
{"keyword":"python", "response":"Python is awesome"}

# Health
GET /api/health
```

### Via Python
```python
from ai_core.chatbot import chatbot

# Chat
response = chatbot.process_message("user1", "hello")

# Learn
chatbot.learn("python", "Python is awesome")

# Get history
history = chatbot.get_conversation_history("user1")
```

---

## 📁 Key Files

### Start Here
- `run_telegram_bot.py` → Launch bot
- `run_api_server.py` → Launch API
- `.env` → Configuration (token already set!)

### Core Logic
- `ai_core/__init__.py` → NLP engine & intent detection
- `ai_core/chatbot.py` → Chatbot logic
- `config/database.py` → SQLite database

### Interfaces
- `telegram_bot/__init__.py` → Telegram integration
- `api/__init__.py` → REST API endpoints

### Testing
- `tests/test_api.py` → API tests
- `test_telegram_connection.py` → Bot connection test

---

## ⚡ Common Tasks

### Run Bot Only
```bash
source venv/bin/activate
python3 run_telegram_bot.py
```

### Run API Only
```bash
source venv/bin/activate
python3 run_api_server.py
# Access: http://localhost:5000/api/health
```

### Run Both (2 terminals)
```bash
# Terminal 1
python3 run_telegram_bot.py

# Terminal 2
python3 run_api_server.py
```

### Test Everything
```bash
source venv/bin/activate
python3 tests/test_api.py
python3 test_telegram_connection.py
```

### Modify NLP Engine
Edit `ai_core/__init__.py` and add to `_load_intents()`:
```python
"custom_intent": [
    r".*\b(pattern1|pattern2)\b.*",
]
```

### Add New Command
Edit `telegram_bot/__init__.py` and add method:
```python
async def custom_command(self, update, context):
    await update.message.reply_text("Response")

# Add to setup_handlers():
self.app.add_handler(CommandHandler("custom", self.custom_command))
```

### Add API Endpoint
Edit `api/__init__.py` and add route:
```python
@app.route('/api/custom', methods=['POST'])
def custom():
    return jsonify({"result": "success"}), 200
```

---

## 🔧 Configuration

Edit `.env` to change:
```env
TELEGRAM_TOKEN=...              # Your bot token (already set)
API_PORT=5000                   # API server port
LOG_LEVEL=INFO                  # DEBUG/INFO/WARNING/ERROR
DEBUG=False                     # True for development
```

---

## 📊 Architecture Overview

```
┌─────────────────────────┐
│  User Input             │
│  (Telegram / API)       │
└────────────┬────────────┘
             │
    ┌────────▼─────────┐
    │ Message Handler  │
    └────────┬─────────┘
             │
    ┌────────▼──────────────┐
    │ AI NLP Engine         │
    │ ├─ Intent Detection   │
    │ ├─ Keyword Extract    │
    │ └─ Response Gen       │
    └────────┬──────────────┘
             │
    ┌────────▼──────────────┐
    │ SQLite Database       │
    │ ├─ conversations      │
    │ ├─ knowledge_base     │
    │ └─ users              │
    └────────┬──────────────┘
             │
    ┌────────▼──────────────┐
    │ Response              │
    │ (back to user)        │
    └───────────────────────┘
```

---

## 🧪 Quick Tests

### Test Bot Connection
```bash
python3 test_telegram_connection.py
```
Expected: "✅ Connection successful!"

### Test API
```bash
python3 tests/test_api.py
```
Expected: "✅ All API tests passed!"

### Test Chat
```bash
python3 -c "
from ai_core.chatbot import chatbot
print(chatbot.process_message('user1', 'hello'))
"
```
Expected: Bot greeting message

---

## 🚨 Troubleshooting

| Problem | Solution |
|---------|----------|
| Bot not responding | Check internet, token, restart |
| Port 5000 in use | Change API_PORT in .env |
| Database error | Delete `data/ai_memory.db`, restart |
| Import error | Run: `pip install -r requirements.txt` |
| Not in venv | Run: `source venv/bin/activate` |

---

## 📚 Learn More

1. **Want to understand the architecture?** → Read `ARCHITECTURE.md`
2. **Want to set up in production?** → Read `DEPLOYMENT.md`
3. **Want to see all code files?** → Read `FILES_OVERVIEW.md`
4. **Want detailed setup?** → Read `SETUP_GUIDE.md`

---

## ✅ Verification Checklist

Before running, make sure:
- ✅ Virtual environment: `ls venv/bin/python`
- ✅ Dependencies: `pip list | grep telegram`
- ✅ Database: `ls data/ai_memory.db`
- ✅ Configuration: `cat .env | grep TOKEN`
- ✅ Connection: `python3 test_telegram_connection.py`

---

## 🎉 You're Ready!

The framework is fully installed and tested.

**Next Step:**
```bash
source venv/bin/activate
python3 run_telegram_bot.py
```

Then chat with **@KijuGramBot** on Telegram! 🎊

---

**Questions?** Check the documentation files or add print statements to debug.
**Stuck?** Try: `LOG_LEVEL=DEBUG python3 run_telegram_bot.py`

Happy coding! 🚀
