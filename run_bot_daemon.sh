#!/bin/bash

# Script để chạy Telegram Bot như một daemon service

PROJECT_DIR="/Users/supra/AppIOSCenter/ai_with_me"
VENV="$PROJECT_DIR/venv"
LOG_FILE="$PROJECT_DIR/bot.log"
PID_FILE="$PROJECT_DIR/bot.pid"

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

start_bot() {
    if [ -f "$PID_FILE" ]; then
        PID=$(cat "$PID_FILE")
        if ps -p $PID > /dev/null 2>&1; then
            echo -e "${YELLOW}Bot already running (PID: $PID)${NC}"
            return
        fi
    fi
    
    echo -e "${GREEN}Starting Telegram Bot...${NC}"
    cd "$PROJECT_DIR"
    source "$VENV/bin/activate"
    nohup python3 run_telegram_bot.py > "$LOG_FILE" 2>&1 &
    NEW_PID=$!
    echo $NEW_PID > "$PID_FILE"
    sleep 2
    
    if ps -p $NEW_PID > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Bot started successfully (PID: $NEW_PID)${NC}"
        echo -e "${GREEN}Logs: $LOG_FILE${NC}"
    else
        echo -e "${RED}❌ Bot failed to start${NC}"
        rm "$PID_FILE"
    fi
}

stop_bot() {
    if [ -f "$PID_FILE" ]; then
        PID=$(cat "$PID_FILE")
        if ps -p $PID > /dev/null 2>&1; then
            echo -e "${YELLOW}Stopping bot (PID: $PID)...${NC}"
            kill -9 "$PID" 2>/dev/null || true
            rm "$PID_FILE"
            echo -e "${GREEN}✅ Bot stopped${NC}"
        fi
    else
        echo -e "${YELLOW}Bot not running${NC}"
    fi
}

status_bot() {
    if [ -f "$PID_FILE" ]; then
        PID=$(cat "$PID_FILE")
        if ps -p $PID > /dev/null 2>&1; then
            echo -e "${GREEN}✅ Bot is running (PID: $PID)${NC}"
            echo ""
            echo "Recent logs:"
            tail -10 "$LOG_FILE"
        else
            echo -e "${RED}❌ Bot is not running (PID file exists but process gone)${NC}"
            rm "$PID_FILE"
        fi
    else
        echo -e "${RED}❌ Bot is not running${NC}"
    fi
}

case "$1" in
    start)
        start_bot
        ;;
    stop)
        stop_bot
        ;;
    restart)
        stop_bot
        sleep 2
        start_bot
        ;;
    status)
        status_bot
        ;;
    logs)
        if [ -f "$LOG_FILE" ]; then
            tail -f "$LOG_FILE"
        else
            echo "No logs yet"
        fi
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|status|logs}"
        exit 1
        ;;
esac
