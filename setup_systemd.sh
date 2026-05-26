#!/bin/bash
# Chạy script này MỘT LẦN trên VPS với quyền root để cài systemd service
# Usage: bash setup_systemd.sh /path/to/deploy

set -e

DEPLOY_PATH="${1:-/opt/akiju-grami}"
SERVICE_NAME="akiju-bot"
SERVICE_FILE="/etc/systemd/system/${SERVICE_NAME}.service"

echo ">>> Deploy path: $DEPLOY_PATH"

# Tạo service file từ template trong repo
sed "s|%DEPLOY_PATH%|$DEPLOY_PATH|g" "$DEPLOY_PATH/akiju-bot.service" > "$SERVICE_FILE"

echo ">>> Đã tạo $SERVICE_FILE"

# Enable và start service
systemctl daemon-reload
systemctl enable "$SERVICE_NAME"
systemctl start "$SERVICE_NAME"

echo ""
echo "=== Hoàn tất! Kiểm tra service ==="
systemctl status "$SERVICE_NAME" --no-pager
echo ""
echo "Các lệnh hữu ích:"
echo "  systemctl status akiju-bot     # xem trạng thái"
echo "  systemctl restart akiju-bot    # restart thủ công"
echo "  journalctl -u akiju-bot -f     # xem log realtime"
