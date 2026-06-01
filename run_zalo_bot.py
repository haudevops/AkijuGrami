"""
Entry point cho Zalo Bot (Flask Webhook Server)
Chạy: python run_zalo_bot.py
"""

import sys
import os
from config import get_config
from config.logger import get_logger
from zalo_bot import zalo_bot

logger = get_logger(__name__)
config = get_config()


def main():
    host = os.getenv("ZALO_WEBHOOK_HOST", "0.0.0.0")
    port = int(os.getenv("ZALO_WEBHOOK_PORT", 5001))

    logger.info("🚀 Khởi động Zalo Bot Webhook Server...")
    logger.info(f"📡 Webhook URL: http://{host}:{port}/zalo/webhook")
    logger.info("⏳ Đang chờ tin nhắn từ Zalo... (Ctrl+C để dừng)")

    try:
        zalo_bot.run(host=host, port=port)
    except KeyboardInterrupt:
        logger.info("🛑 Zalo Bot bị dừng bởi người dùng")
        sys.exit(0)
    except ValueError as e:
        logger.error(f"❌ Lỗi cấu hình: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"❌ Lỗi không mong đợi: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
