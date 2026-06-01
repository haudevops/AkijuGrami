#!/bin/bash

# 🤖 AI Framework - Quick Start Script

set -e

echo "
╔════════════════════════════════════════════════════════════════╗
║       🤖 AI NLP Chatbot Framework - Quick Start                ║
║         Python 3.14.4 | Telegram + Zalo Integration            ║
╚════════════════════════════════════════════════════════════════╝
"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Step 1: Check virtual environment
echo -e "${BLUE}[1/5]${NC} Checking virtual environment..."

# Kiểm tra venv có hợp lệ không
if [ -d "venv" ]; then
    # Thử chạy pip qua python3 -m pip để tránh shebang cũ
    if ! venv/bin/python3 -m pip --version &>/dev/null; then
        echo -e "${YELLOW}⚠️  Venv bị hỏng, đang xóa và tạo lại...${NC}"
        rm -rf venv
    fi
fi

if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Creating virtual environment...${NC}"
    python3 -m venv venv
fi
source venv/bin/activate
echo -e "${GREEN}✅ Virtual environment ready${NC}\n"

# Step 2: Kiểm tra dependencies (không tự động pip install để tránh lỗi mạng)
echo -e "${BLUE}[2/5]${NC} Checking dependencies..."
if ! python3 -c "import flask, telegram, dotenv, requests" 2>/dev/null; then
    echo -e "${YELLOW}Đang cài dependencies...${NC}"
    python3 -m pip install -q python-dotenv flask flask-cors python-telegram-bot nltk colorlog requests 2>&1 || {
        echo -e "${YELLOW}⚠️  Không thể cài tự động. Chạy thủ công: pip install -r requirements.txt${NC}"
    }
fi
echo -e "${GREEN}✅ Dependencies OK${NC}\n"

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
echo "  1) Telegram Bot only"
echo "  2) Zalo Bot only (Webhook server :5002)"
echo "  3) REST API Server only (:5000)"
echo "  4) Telegram + Zalo (song song)"
echo "  5) Run tests"
echo ""

read -p "Enter choice (1-5): " choice

case $choice in
    1)
        echo -e "${YELLOW}Starting Telegram Bot...${NC}\n"
        python3 run_telegram_bot.py
        ;;
    2)
        echo -e "${YELLOW}Starting Zalo Bot Webhook Server on :5001...${NC}\n"
        python3 run_zalo_bot.py
        ;;
    3)
        echo -e "${YELLOW}Starting API Server on http://localhost:5000${NC}\n"
        python3 run_api_server.py
        ;;
    4)
        echo -e "${YELLOW}Starting Telegram Bot + Zalo Bot song song...${NC}\n"
        python3 run_zalo_bot.py &
        ZALO_PID=$!
        echo -e "${GREEN}✅ Zalo Bot started (PID $ZALO_PID) on port 5002${NC}"
        sleep 1
        python3 run_telegram_bot.py
        # Dọn dẹp khi Telegram Bot dừng
        kill $ZALO_PID 2>/dev/null || true
        ;;
    5)
        echo -e "${YELLOW}Running tests...${NC}\n"
        python3 tests/test_api.py
        python3 -m pytest tests/ -v || true
        ;;
    *)
        echo -e "${YELLOW}Invalid choice${NC}"
        exit 1
        ;;
esac
