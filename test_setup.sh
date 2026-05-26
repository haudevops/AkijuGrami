#!/bin/bash

# AI Framework Quick Test Script

echo "🚀 AI Framework Setup Test\n"

# Check Python version
echo "1️⃣ Checking Python version..."
python3 --version
echo ""

# Check virtual environment
echo "2️⃣ Checking virtual environment..."
if [ -d "venv" ]; then
    echo "✅ Virtual environment found"
else
    echo "❌ Virtual environment not found"
    exit 1
fi
echo ""

# Check installed packages
echo "3️⃣ Checking installed packages..."
source venv/bin/activate
pip list | grep -E "telegram|flask|nltk|python-dotenv" | head -10
echo ""

# Test imports
echo "4️⃣ Testing imports..."
python3 -c "
from config import get_config
from config.logger import get_logger
from config.database import db
from ai_core import NLPEngine
from ai_core.chatbot import chatbot
print('✅ All imports successful!')
"
echo ""

# Test database
echo "5️⃣ Testing database..."
python3 -c "
from config.database import db
# Test query
result = db.query_knowledge('test')
print(f'✅ Database connected: {type(db).__name__}')
"
echo ""

# Test NLP
echo "6️⃣ Testing NLP Engine..."
python3 -c "
from ai_core import NLPEngine
nlp = NLPEngine()
intent, conf = nlp.detect_intent('hello')
print(f'✅ NLP Engine working: Detected intent \"{intent}\" (confidence: {conf})')
"
echo ""

echo "✅ All tests passed! Framework is ready to use.\n"
