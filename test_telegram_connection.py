#!/usr/bin/env python3
"""
Telegram Bot - Connection Test
Kiểm tra kết nối với Telegram API trước khi chạy bot
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from config import get_config
from config.logger import get_logger
import requests

logger = get_logger(__name__)
config = get_config()

async def test_connection():
    """Test Telegram API connection"""
    
    print("\n" + "="*60)
    print("🤖 Telegram Bot - Connection Test")
    print("="*60 + "\n")
    
    token = config.TELEGRAM_TOKEN
    
    if not token:
        logger.error("❌ TELEGRAM_TOKEN not set in .env file")
        return False
    
    logger.info(f"Token: {token[:20]}...")
    
    try:
        # Test getMe endpoint
        url = f"https://api.telegram.org/bot{token}/getMe"
        logger.info(f"Testing connection to Telegram API...")
        
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            if data.get('ok'):
                bot_info = data.get('result', {})
                logger.info("✅ Connection successful!")
                logger.info(f"Bot ID: {bot_info.get('id')}")
                logger.info(f"Bot Username: @{bot_info.get('username')}")
                logger.info(f"Bot Name: {bot_info.get('first_name')}")
                return True
            else:
                error = data.get('description', 'Unknown error')
                logger.error(f"❌ API Error: {error}")
                return False
        else:
            logger.error(f"❌ HTTP Error {response.status_code}")
            return False
    
    except requests.exceptions.Timeout:
        logger.error("❌ Connection timeout - check internet connection")
        return False
    except requests.exceptions.ConnectionError:
        logger.error("❌ Connection error - cannot reach Telegram API")
        return False
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        return False

async def main():
    """Main test"""
    success = await test_connection()
    
    print()
    if success:
        logger.info("✅ Ready to run bot with: python3 run_telegram_bot.py")
    else:
        logger.warning("⚠️  Check your token and internet connection")
    print()
    
    return 0 if success else 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
