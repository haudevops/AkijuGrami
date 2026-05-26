import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from config import get_config
from config.logger import get_logger
from ai_core.chatbot import chatbot

logger = get_logger(__name__)
config = get_config()

class TelegramBotHandler:
    """Telegram Bot Handler"""
    
    def __init__(self):
        self.token = config.TELEGRAM_TOKEN
        self.app = None
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        user = update.effective_user
        user_id = str(user.id)
        
        welcome_message = f"""
🤖 Xin chào {user.first_name}!

Tôi là AI Bot, một trợ lý thông minh có thể:
✅ Trả lời câu hỏi của bạn
✅ Ghi nhớ cuộc trò chuyện
✅ Học hỏi từ bạn

Hãy gõ /help để xem thêm lệnh!
        """
        await update.message.reply_text(welcome_message)
        logger.info(f"New user started: {user.username or user_id}")
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command"""
        help_text = """
📋 **Các Lệnh Có Sẵn:**

/start - Bắt đầu
/help - Hiển thị trợ giúp
/history - Xem lịch sử chat
/learn <keyword> <response> - Dạy tôi điều gì đó mới
/status - Kiểm tra trạng thái

📝 **Cách Sử Dụng:**
- Gửi tin nhắn bình thường để chat
- Tôi sẽ trả lời thông minh dựa trên ý định của bạn
        """
        await update.message.reply_text(help_text, parse_mode="Markdown")
    
    async def history_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /history command"""
        user_id = str(update.effective_user.id)
        history = chatbot.get_conversation_history(user_id)
        
        if not history:
            await update.message.reply_text("📭 Không có lịch sử chat.")
            return
        
        history_text = "📜 **Lịch Sử Chat:**\n\n"
        for user_msg, bot_msg, timestamp in reversed(history):
            history_text += f"👤 {user_msg}\n🤖 {bot_msg}\n"
        
        await update.message.reply_text(history_text, parse_mode="Markdown")
    
    async def learn_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /learn command"""
        if not context.args or len(context.args) < 2:
            await update.message.reply_text("❌ Sử dụng: /learn <keyword> <response>")
            return
        
        keyword = context.args[0]
        response = " ".join(context.args[1:])
        
        chatbot.learn(keyword, response)
        await update.message.reply_text(f"✅ Tôi đã học: {keyword}")
        logger.info(f"Bot learned from {update.effective_user.username}: {keyword}")
    
    async def status_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /status command"""
        status_text = """
✅ **Bot Status: ONLINE**

🔧 Features:
- Gemini AI Engine: Active
- Database: Connected
- Telegram API: Connected

💾 Database: SQLite (ao\\_memory.db)
🤖 AI Model: Google Gemini 1.5 Flash
        """
        await update.message.reply_text(status_text, parse_mode="Markdown")
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle regular messages"""
        user = update.effective_user
        user_id = str(user.id)
        user_message = update.message.text
        
        logger.info(f"Message from {user.username or user_id}: {user_message}")
        
        # Gửi 'typing' indicator
        await update.message.chat.send_action("typing")
        
        # Xử lý message qua AI
        response = chatbot.process_message(user_id, user_message)
        
        # Gửi response
        await update.message.reply_text(response)
    
    def setup_handlers(self):
        """Thiết lập các handlers"""
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("history", self.history_command))
        self.app.add_handler(CommandHandler("learn", self.learn_command))
        self.app.add_handler(CommandHandler("status", self.status_command))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
    
    async def run(self):
        """Chạy bot"""
        if not self.token:
            raise ValueError("TELEGRAM_TOKEN not set in .env")
        
        self.app = Application.builder().token(self.token).build()
        self.setup_handlers()
        
        logger.info("Starting Telegram Bot...")
        await self.app.initialize()
        await self.app.start()
        await self.app.updater.start_polling(allowed_updates=Update.ALL_TYPES)
        logger.info("✅ Bot is polling for updates... Waiting for messages...")
        
        # Giữ bot chạy liên tục với polling
        try:
            while True:
                await asyncio.sleep(1)
        except KeyboardInterrupt:
            logger.info("Shutting down...")
            await self.stop()
    
    async def stop(self):
        """Dừng bot"""
        if self.app:
            await self.app.stop()
            logger.info("Bot stopped")

# Global bot instance
telegram_bot = TelegramBotHandler()
