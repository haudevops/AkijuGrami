# 📂 Complete Files Overview

## Project Root Files

### Configuration
- **`.env`** - Environment variables (Telegram token, API port, logging level)
- **`requirements.txt`** - Python dependencies (pip install -r requirements.txt)

### Entry Points
- **`run_telegram_bot.py`** - Start Telegram Bot (main entry point for bot)
- **`run_api_server.py`** - Start REST API Server (Flask server)
- **`start.sh`** - Interactive launcher script (choose bot/api/tests)

### Testing
- **`test_telegram_connection.py`** - Verify Telegram API connection
- **`test_setup.sh`** - Shell script to test setup

### Documentation
- **`README.md`** - Project overview and features
- **`QUICK_START.md`** - 5-minute quick start guide ⭐ START HERE
- **`SETUP_GUIDE.md`** - Detailed setup and deployment guide
- **`ARCHITECTURE.md`** - System architecture and diagrams
- **`DEPLOYMENT.md`** - Production deployment checklist
- **`FILES_OVERVIEW.md`** - This file
- **`INSTALLATION_SUMMARY.txt`** - Installation complete summary

---

## Module Structure

### `config/` - Configuration & Setup

**`config/__init__.py`** (1409 bytes)
- `Config` class - Base configuration
- `DevelopmentConfig` - Development environment settings
- `ProductionConfig` - Production environment settings
- `get_config()` - Get appropriate config based on environment
- Automatically initializes required directories

**`config/logger.py`** (1111 bytes)
- `Logger` class - Centralized logging system
- Colored console output (DEBUG=cyan, INFO=green, WARNING=yellow, ERROR=red)
- `get_logger(name)` - Get logger instance for any module

**`config/database.py`** (3937 bytes)
- `Database` class - SQLite database manager
- `init_db()` - Initialize database with 3 tables
- `get_connection()` - Get database connection
- `save_conversation()` - Save user messages
- `get_conversation_history()` - Retrieve chat history
- `add_knowledge()` - Add to knowledge base
- `query_knowledge()` - Lookup knowledge
- Global `db` instance - Use anywhere with `from config.database import db`

### `ai_core/` - AI NLP Engine

**`ai_core/__init__.py`** (3882 bytes)
- `NLPEngine` class - Natural Language Processing
  - `_load_intents()` - Define intent patterns (greeting, help, farewell, name, time)
  - `_load_responses()` - Response templates for each intent
  - `detect_intent()` - Identify user intent from text
  - `generate_response()` - Create appropriate response
  - `extract_keywords()` - Parse keywords from text
  - `get_context()` - Get context from conversation history

**`ai_core/chatbot.py`** (1925 bytes)
- `ChatbotAI` class - Main chatbot logic
  - `process_message()` - Handle incoming messages (detect intent → check knowledge → generate response)
  - `learn()` - Add new knowledge to database
  - `get_conversation_history()` - Retrieve user history
- Global `chatbot` instance - Use anywhere with `from ai_core.chatbot import chatbot`

### `telegram_bot/` - Telegram Bot

**`telegram_bot/__init__.py`** (4960 bytes)
- `TelegramBotHandler` class - Telegram Bot integration
  - `start_command()` - /start handler
  - `help_command()` - /help handler
  - `history_command()` - /history handler
  - `learn_command()` - /learn <keyword> <response> handler
  - `status_command()` - /status handler
  - `handle_message()` - Regular text message handler
  - `setup_handlers()` - Configure all command handlers
  - `run()` - Start bot polling
  - `stop()` - Graceful shutdown
- Global `telegram_bot` instance

**`run_telegram_bot.py`** (472 bytes)
- Entry point for Telegram Bot
- Async main loop with keyboard interrupt handling

### `api/` - REST API Server

**`api/__init__.py`** (2946 bytes)
- Flask app with CORS support
- Routes:
  - `GET /api/health` - Health check
  - `POST /api/chat` - Send message
  - `GET /api/history` - Get conversation history
  - `POST /api/learn` - Teach bot
  - Error handlers for 404 and 500

**`run_api_server.py`** (323 bytes)
- Entry point for REST API Server
- Runs Flask on localhost:5000

### `tests/` - Unit Tests

**`tests/test_ai.py`** (1585 bytes)
- `TestNLPEngine` - Test NLP Engine
  - `test_greeting_detection()` - Test intent detection
  - `test_help_detection()`
  - `test_farewell_detection()`
  - `test_keyword_extraction()`
- `TestChatbot` - Test Chatbot AI
  - `test_process_message()` - Test message processing
  - `test_learn()` - Test learning capability

**`tests/test_api.py`** (1472 bytes)
- API integration tests
- Tests all 4 endpoints
- Verifies request/response format
- Checks database integration

### `data/` - Database & Storage

**`data/ai_memory.db`** (SQLite database)
- Created automatically on first run
- Tables:
  - `conversations` - Chat history (id, user_id, user_message, bot_response, timestamp)
  - `knowledge_base` - Learned knowledge (id, keyword, response, confidence)
  - `users` - User profiles (user_id, username, first_name, last_name, interaction_count)

---

## File Statistics

| Category | Files | Size | Purpose |
|----------|-------|------|---------|
| Configuration | 3 | ~6.5 KB | Config, logging, database |
| AI Engine | 2 | ~5.8 KB | NLP and chatbot logic |
| Telegram | 1 | ~5.0 KB | Telegram integration |
| API | 1 | ~3.0 KB | REST API endpoints |
| Tests | 2 | ~3.0 KB | Unit tests |
| Entry Points | 3 | ~0.8 KB | Main scripts |
| Documentation | 7 | ~20 KB | Guides and architecture |
| **Total** | **22** | **~44 KB** | **Core + Docs** |

---

## How to Navigate

### I want to...

**Learn what the project does:**
→ Read `README.md` first

**Get started in 5 minutes:**
→ Follow `QUICK_START.md`

**Understand the system:**
→ Read `ARCHITECTURE.md`

**Set up in production:**
→ Read `DEPLOYMENT.md`

**Add a new feature:**
1. For new intent: Edit `ai_core/__init__.py`
2. For new command: Edit `telegram_bot/__init__.py`
3. For new API endpoint: Edit `api/__init__.py`

**Run the bot:**
→ Execute `python3 run_telegram_bot.py`

**Test everything:**
→ Run `python3 tests/test_api.py`

**See connections:**
→ Run `python3 test_telegram_connection.py`

---

## Key Implementation Details

### Message Processing Flow
```
User Message (Telegram/API)
    ↓
telegram_bot/__init__.py::handle_message()
    ↓
ai_core/chatbot.py::process_message()
    ↓
1. NLPEngine::detect_intent() - What does user want?
2. NLPEngine::extract_keywords() - What are key words?
3. database.query_knowledge() - Do we have stored answer?
4. If yes: use stored response
   If no: NLPEngine::generate_response() - Use template
    ↓
database.save_conversation() - Store for learning
    ↓
Response back to user
```

### Intent Detection
- Uses regex patterns in `ai_core/__init__.py`
- Patterns for: greeting, help, farewell, name, time
- Returns (intent, confidence_score)
- Default intent if no match

### Knowledge Storage
- SQLite database in `data/ai_memory.db`
- 3 tables for different data types
- Persistent across restarts
- Queryable for responses

### Telegram Integration
- Uses `python-telegram-bot` library
- Async/await pattern for non-blocking
- Typing indicator for UX
- 5 built-in commands + text handling

### REST API
- Flask framework
- CORS enabled for cross-origin requests
- 4 main endpoints + health check
- JSON request/response format

---

## Dependencies Map

```
run_telegram_bot.py
├── telegram_bot/__init__.py
│   ├── ai_core/chatbot.py
│   │   ├── ai_core/__init__.py (NLPEngine)
│   │   ├── config/database.py
│   │   └── config/logger.py
│   ├── config/__init__.py
│   └── config/logger.py
└── asyncio

run_api_server.py
├── api/__init__.py
│   ├── ai_core/chatbot.py
│   ├── config/__init__.py
│   └── flask + flask_cors
├── config/logger.py
└── flask

tests/test_api.py
├── api/__init__.py
└── flask testing

config/__init__.py
└── dotenv
```

---

## Code Quality

- **Logging**: Every module uses centralized logger
- **Configuration**: Environment-based config management
- **Error Handling**: Try/except in critical sections
- **Documentation**: Docstrings in classes and methods
- **Testing**: Unit tests for core functionality
- **Modularity**: Clear separation of concerns
- **Reusability**: Global instances for single responsibility

---

**Total Lines of Code**: ~500 (core logic only)
**Total Lines of Documentation**: ~2000+
**Supported Python Version**: 3.14.4+
**Status**: ✅ Production Ready
