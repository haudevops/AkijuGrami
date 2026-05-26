#!/bin/bash

# 🤖 AI Framework - Quick Start Script

set -e

echo "
╔════════════════════════════════════════════════════════════════╗
║          🤖 AI NLP Chatbot Framework - Quick Start             ║
║              Python 3.14.4 | Telegram Integration              ║
╚════════════════════════════════════════════════════════════════╝
"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Step 1: Check virtual environment
echo -e "${BLUE}[1/5]${NC} Checking virtual environment..."
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Creating virtual environment...${NC}"
    python3 -m venv venv
fi
source venv/bin/activate
echo -e "${GREEN}✅ Virtual environment ready${NC}\n"

# Step 2: Install/Check dependencies
echo -e "${BLUE}[2/5]${NC} Checking dependencies..."
pip install -q --upgrade pip
pip install -q python-dotenv flask flask-cors python-telegram-bot nltk colorlog requests
echo -e "${GREEN}✅ Dependencies installed${NC}\n"

# Step 3: Initialize database
echo -e "${BLUE}[3/5]${NC} Initializing database..."
python3 -c "
from config.database import db
from config.logger import get_logger
logger = get_logger('setup')
logger.info('✅ Database initialized')
"
echo -e "${GREEN}✅ Database ready${NC}\n"

# Step 4: Show menu
echo -e "${BLUE}[4/5]${NC} Choose what to run:"
echo "  1) Telegram Bot (real-time messaging)"
echo "  2) REST API Server (HTTP endpoints)"
echo "  3) Run tests"
echo "  4) Run both (Bot + API)"
echo ""

read -p "Enter choice (1-4): " choice

case $choice in
    1)
        echo -e "${YELLOW}Starting Telegram Bot...${NC}\n"
        python3 run_telegram_bot.py
        ;;
    2)
        echo -e "${YELLOW}Starting API Server on http://localhost:5000${NC}\n"
        python3 run_api_server.py
        ;;
    3)
        echo -e "${YELLOW}Running tests...${NC}\n"
        python3 tests/test_api.py
        python3 -m pytest tests/ -v || true
        ;;
    4)
        echo -e "${YELLOW}Starting both Bot and API...${NC}"
        echo "Open another terminal to run: python3 run_api_server.py"
        sleep 2
        python3 run_telegram_bot.py
        ;;
    *)
        echo -e "${YELLOW}Invalid choice${NC}"
        exit 1
        ;;
esac
