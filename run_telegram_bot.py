import asyncio
import sys
from telegram_bot import telegram_bot
from config.logger import get_logger

logger = get_logger(__name__)

async def main():
    """Main entry point cho Telegram Bot"""
    try:
        logger.info("🚀 Khởi động Telegram Bot...")
        logger.info("⏳ Bot đang chờ tin nhắn... (Nhấn Ctrl+C để dừng)")
        await telegram_bot.run()
    except KeyboardInterrupt:
        logger.info("🛑 Bot bị dừng bởi người dùng")
        await telegram_bot.stop()
        sys.exit(0)
    except Exception as e:
        logger.error(f"❌ Lỗi bot: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Tạm biệt!")
        sys.exit(0)
