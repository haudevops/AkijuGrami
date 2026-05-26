# AI NLP Chatbot Framework with Telegram Integration

Một framework AI đầy đủ được xây dựng bằng Python 3.14.4, hỗ trợ NLP, Chatbot, và Telegram Bot integration.

## 📋 Features

- ✅ **NLP Engine**: Xử lý ngôn ngữ tự nhiên với spaCy & NLTK
- ✅ **Chatbot AI**: Hệ thống trả lời thông minh & học tập từ hội thoại
- ✅ **Telegram Bot**: Tích hợp bot Telegram để giao tiếp trực tiếp
- ✅ **Memory System**: Lưu trữ cuộc trò chuyện & học tập
- ✅ **Extensible Architecture**: Dễ dàng mở rộng tính năng
- ✅ **Deployment Ready**: Cấu hình sẵn cho production

## 🚀 Quick Start

### 1. Cài đặt môi trường

```bash
python3.14 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 2. Cấu hình Bot

Tạo file `.env` với token Telegram của bạn (đã có sẵn)

### 3. Chạy Bot

```bash
python run_telegram_bot.py
```

### 4. Chạy API Server (optional)

```bash
python run_api_server.py
```

## 📁 Project Structure

```
ai_with_me/
├── config/              # Cấu hình toàn cục
├── ai_core/             # Lõi NLP & Chatbot
├── telegram_bot/        # Telegram Bot Handler
├── api/                 # REST API Server
├── data/                # Database & Models
├── tests/               # Unit Tests
├── run_telegram_bot.py  # Telegram Bot Entry Point
├── run_api_server.py    # API Server Entry Point
├── requirements.txt     # Dependencies
└── .env                 # Environment Variables
```

## 🔌 API Endpoints

- `POST /api/chat` - Gửi tin nhắn
- `GET /api/health` - Kiểm tra trạng thái
- `POST /api/train` - Huấn luyện model
- `GET /api/memory` - Lấy lịch sử trò chuyện

## 📚 Documentation

Xem chi tiết tại `/docs` hoặc từng module

---

**Version**: 1.0.0 | **Python**: 3.14.4+
