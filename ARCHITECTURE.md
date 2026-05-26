# 🏗️ AI Framework Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     🤖 AI Framework (Python 3.14)                │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────┐      ┌──────────────────────────┐
│  INTERFACES             │      │  CORE ENGINE             │
├─────────────────────────┤      ├──────────────────────────┤
│                         │      │                          │
│  📱 Telegram Bot        │◄────►│  🧠 NLP Engine           │
│  (@KijuGramBot)         │      │  ├─ Intent Detection    │
│  ├─ /start              │      │  ├─ Keyword Extraction  │
│  ├─ /help               │      │  └─ Response Generation │
│  ├─ /learn              │      │                          │
│  ├─ /history            │      │  🤖 Chatbot AI          │
│  └─ /status             │      │  ├─ Message Processing  │
│                         │      │  ├─ Context Learning    │
│  🌐 REST API            │◄────►│  └─ History Management  │
│  (localhost:5000)       │      │                          │
│  ├─ POST /api/chat      │      │                          │
│  ├─ GET  /api/history   │      │                          │
│  ├─ POST /api/learn     │      │                          │
│  └─ GET  /api/health    │      │                          │
│                         │      │                          │
└─────────────────────────┘      └──────────────────────────┘
         ▲                                    ▲
         │                                    │
         └────────────────┬───────────────────┘
                          │
                          ▼
        ┌─────────────────────────────────┐
        │  📊 DATA LAYER                  │
        ├─────────────────────────────────┤
        │                                 │
        │  SQLite Database                │
        │  (data/ai_memory.db)            │
        │                                 │
        │  ├─ conversations               │
        │  ├─ knowledge_base              │
        │  └─ users                       │
        │                                 │
        └─────────────────────────────────┘
```

## Module Structure

```
ai_with_me/
│
├── 📁 config/                    (Configuration & Setup)
│   ├── __init__.py              → Config management (get_config, DevelopmentConfig, ProductionConfig)
│   ├── logger.py                → Colored logging system (get_logger)
│   └── database.py              → SQLite database manager (Database, db)
│
├── 📁 ai_core/                  (AI Engine)
│   ├── __init__.py              → NLPEngine class
│   │                              - detect_intent()
│   │                              - generate_response()
│   │                              - extract_keywords()
│   │                              - get_context()
│   └── chatbot.py               → ChatbotAI class
│                                  - process_message()
│                                  - learn()
│                                  - get_conversation_history()
│
├── 📁 telegram_bot/             (Telegram Bot)
│   └── __init__.py              → TelegramBotHandler class
│                                  - start_command()
│                                  - help_command()
│                                  - handle_message()
│                                  - learn_command()
│                                  - etc.
│
├── 📁 api/                      (REST API)
│   └── __init__.py              → Flask app with routes
│                                  - /api/health
│                                  - /api/chat
│                                  - /api/history
│                                  - /api/learn
│
├── 📁 data/                     (Database & Storage)
│   └── ai_memory.db             → SQLite database
│
├── 📁 tests/                    (Unit Tests)
│   ├── test_ai.py               → NLP & Chatbot tests
│   └── test_api.py              → API endpoint tests
│
├── 🔧 Configuration Files
│   ├── .env                     → Environment variables
│   └── requirements.txt          → Python dependencies
│
├── 🚀 Entry Points
│   ├── run_telegram_bot.py      → Start Telegram Bot
│   ├── run_api_server.py        → Start REST API
│   └── start.sh                 → Interactive launcher
│
└── 📖 Documentation
    ├── README.md                 → Project overview
    ├── QUICK_START.md            → 5-minute setup
    ├── SETUP_GUIDE.md            → Detailed guide
    └── ARCHITECTURE.md           → This file
```

## Data Flow Diagram

```
User Input (Telegram/API)
        │
        ▼
┌─────────────────────┐
│  MessageHandler     │
│  (telegram_bot)     │
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│  ChatbotAI          │
│  .process_message   │
└─────────────────────┘
        │
        ├─►► 1. NLPEngine.detect_intent()
        │       ▼
        │   Pattern matching regex
        │       ▼
        │   Return (intent, confidence)
        │
        ├─►► 2. extract_keywords()
        │       ▼
        │   Tokenize & filter words
        │       ▼
        │   Get list of keywords
        │
        ├─►► 3. database.query_knowledge()
        │       ▼
        │   SQLite lookup
        │       ▼
        │   Return matched response or None
        │
        └─►► 4. generate_response()
                ▼
            If knowledge found: use it
            Else: random from templates
                ▼
            Return response text
                │
                ▼
        ┌─────────────────────┐
        │ database.save()     │
        │ Store conversation  │
        └─────────────────────┘
                │
                ▼
        Return to user (Telegram/API)
```

## Database Schema

```
TABLE: conversations
┌─────────────┬──────────────┬────────────────┐
│ id (PK)     │ user_id      │ user_message   │
├─────────────┼──────────────┼────────────────┤
│ 1           │ "user123"    │ "hello"        │
│ 2           │ "user123"    │ "what is AI?"  │
│ 3           │ "user456"    │ "hi"           │
└─────────────┴──────────────┴────────────────┘
(Also: bot_response, timestamp, sentiment)

TABLE: knowledge_base
┌─────────────┬──────────────┬────────────────┐
│ id (PK)     │ keyword      │ response       │
├─────────────┼──────────────┼────────────────┤
│ 1           │ "python"     │ "It's awesome" │
│ 2           │ "ai"         │ "Artificial..." │
└─────────────┴──────────────┴────────────────┘
(Also: confidence, created_at)

TABLE: users
┌─────────────┬──────────────┬────────────────┐
│ user_id (PK)│ username     │ interaction_count │
├─────────────┼──────────────┼────────────────┤
│ "user123"   │ "john_doe"   │ 5              │
└─────────────┴──────────────┴────────────────┘
```

## Deployment Architecture

```
┌──────────────────────────────────────────┐
│  Production Environment (Linux/Docker)   │
├──────────────────────────────────────────┤
│                                          │
│  ┌────────────────────────────────────┐  │
│  │  Docker Container / Systemd Service   │
│  │                                    │  │
│  │  ┌──────────────────────────────┐ │  │
│  │  │ Telegram Bot Process         │ │  │
│  │  │ (python3 run_telegram_bot.py)│ │  │
│  │  └──────────────────────────────┘ │  │
│  │                                    │  │
│  │  ┌──────────────────────────────┐ │  │
│  │  │ REST API Server              │ │  │
│  │  │ (python3 run_api_server.py)  │ │  │
│  │  │ Port: 5000                   │ │  │
│  │  └──────────────────────────────┘ │  │
│  │                                    │  │
│  │  ┌──────────────────────────────┐ │  │
│  │  │ Database (SQLite)            │ │  │
│  │  │ /app/data/ai_memory.db       │ │  │
│  │  └──────────────────────────────┘ │  │
│  │                                    │  │
│  └────────────────────────────────────┘  │
│                                          │
└──────────────────────────────────────────┘
         ▲                       ▲
         │                       │
    Telegram API            External APIs
```

## Extensibility Points

```
┌─────────────────────────────────────┐
│  Easy Customization Areas           │
├─────────────────────────────────────┤
│                                     │
│  1. Add Intent (ai_core/__init__.py) │
│     - Add pattern to intents dict   │
│     - Add responses to responses    │
│                                     │
│  2. Add Command (telegram_bot/)     │
│     - Create async command handler  │
│     - Add to setup_handlers()       │
│                                     │
│  3. Add API Endpoint (api/)         │
│     - Create Flask route with @app  │
│     - Add business logic            │
│                                     │
│  4. Add Database Table (config/)    │
│     - Modify init_db() method       │
│     - Add CRUD methods              │
│                                     │
│  5. Modify Response Logic           │
│     - Generate_response() function  │
│     - Process_message() method      │
│                                     │
└─────────────────────────────────────┘
```

## Technology Stack

```
Frontend/Interface:
├─ Telegram Bot API (python-telegram-bot)
└─ REST API (Flask + Flask-CORS)

Core AI:
├─ NLP Pattern Matching (regex)
├─ Intent Detection
├─ Knowledge Base Lookup
└─ Response Generation

Backend:
├─ Python 3.14.4
├─ SQLite Database
└─ Logging System

DevOps:
├─ Virtual Environment (venv)
├─ Docker (optional)
└─ Systemd (optional)
```

## Performance Considerations

```
Optimization Areas:
├─ Response Time
│  └─ Cache frequently used responses
│
├─ Database
│  └─ Add indexes on user_id, keyword
│
├─ Intent Detection
│  └─ Use ML models for better accuracy
│
├─ Scalability
│  └─ Load balance multiple bot instances
│
└─ Memory
   └─ Implement conversation pruning
```

---

**Last Updated**: 2026-05-26 | **Version**: 1.0.0
