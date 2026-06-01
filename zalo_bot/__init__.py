"""
Zalo Bot Handler - Zalo Bot Manager Integration
Nhận tin nhắn qua Webhook, trả lời qua Zalo Bot API
"""

import hashlib
import hmac
import json
import requests
import threading
from flask import Flask, request, jsonify
from config import get_config
from config.logger import get_logger
from ai_core.chatbot import chatbot

logger = get_logger(__name__)
config = get_config()

ZALO_API_BASE = "https://bot-api.zaloplatforms.com"


class ZaloBotHandler:
    """Zalo Bot Manager Handler (Webhook + REST API)"""

    def __init__(self):
        self.token = config.ZALO_BOT_TOKEN
        self.secret = config.ZALO_BOT_SECRET
        self.app = Flask(__name__)
        self._register_routes()

    # ------------------------------------------------------------------ #
    #  Xác minh chữ ký Zalo (HMAC-SHA256)                                 #
    # ------------------------------------------------------------------ #
    def _verify_signature(self, raw_body: bytes, sig_header: str) -> bool:
        if not self.secret:
            return True  # bỏ qua verify nếu chưa set secret
        try:
            expected = hmac.new(
                self.secret.encode(), raw_body, hashlib.sha256
            ).hexdigest()
            return hmac.compare_digest(expected, sig_header or "")
        except Exception as e:
            logger.error(f"[Zalo] Signature verify error: {e}")
            return False

    # ------------------------------------------------------------------ #
    #  Lấy user_id từ nhiều cấu trúc payload khác nhau                   #
    # ------------------------------------------------------------------ #
    def _extract_user_id(self, payload: dict) -> str:
        """Lấy chat_id để gửi tin nhắn lại."""
        msg = payload.get("message", {})
        return (
            msg.get("chat", {}).get("id")          # message.chat.id  ← Zalo Bot Manager
            or msg.get("from", {}).get("id")
            or payload.get("sender", {}).get("id")
            or payload.get("user_id_by_app")
            or payload.get("user_id")
            or ""
        )

    def _extract_text(self, payload: dict) -> str:
        """Lấy nội dung text từ payload."""
        msg = payload.get("message", {})
        return (
            msg.get("text")                         # message.text  ← Zalo Bot Manager
            or payload.get("text")
            or ""
        ).strip()

    # ------------------------------------------------------------------ #
    #  Gửi tin nhắn qua Zalo Bot API                                      #
    # ------------------------------------------------------------------ #
    def send_message(self, user_id: str, text: str) -> bool:
        if not self.token:
            logger.error("[Zalo] ZALO_BOT_TOKEN chưa được thiết lập.")
            return False

        # Format: /bot{TOKEN}/sendMessage  (giống Telegram)
        url = f"{ZALO_API_BASE}/bot{self.token}/sendMessage"
        payload = {
            "chat_id": user_id,
            "text": text,
        }
        headers = {"Content-Type": "application/json"}
        try:
            resp = requests.post(url, json=payload, headers=headers, timeout=10)
            logger.info(f"[Zalo] send_message HTTP {resp.status_code} → {resp.text[:200]}")
            data = resp.json()
            # Zalo trả về ok=true nếu thành công
            if data.get("ok") is True or data.get("error") == 0:
                logger.info(f"[Zalo] ✅ Sent to {user_id}")
                return True
            else:
                logger.warning(f"[Zalo] API error: {data}")
                return False
        except Exception as e:
            logger.error(f"[Zalo] send_message exception: {e}")
            return False

    # ------------------------------------------------------------------ #
    #  Xử lý tin nhắn                                                     #
    # ------------------------------------------------------------------ #
    def _handle_message_event(self, payload: dict):
        user_id = self._extract_user_id(payload)
        text = self._extract_text(payload)

        logger.info(f"[Zalo] user_id='{user_id}' text='{text[:80]}'")

        if not user_id:
            logger.warning(f"[Zalo] Không tìm được user_id trong payload: {payload}")
            return
        if not text:
            logger.warning(f"[Zalo] Tin nhắn rỗng từ {user_id}")
            return

        if text.startswith("/"):
            self._handle_command(user_id, text)
        else:
            response = chatbot.process_message(f"zalo_{user_id}", text)
            self.send_message(user_id, response)

    def _handle_command(self, user_id: str, text: str):
        cmd = text.split()[0].lower()
        if cmd == "/start":
            self.send_message(
                user_id,
                "👋 Xin chào! Tôi là AI Bot.\nGõ /help để xem danh sách lệnh.",
            )
        elif cmd == "/help":
            self.send_message(
                user_id,
                "📋 Lệnh có sẵn:\n"
                "/start  - Bắt đầu\n"
                "/help   - Trợ giúp\n"
                "/status - Kiểm tra trạng thái\n\n"
                "💬 Hoặc nhắn bất kỳ điều gì để chat với AI!",
            )
        elif cmd == "/status":
            self.send_message(
                user_id,
                "✅ Zalo Bot: ONLINE\n"
                "🤖 AI: Gemini / Groq (fallback)\n"
                "💾 DB: SQLite",
            )
        else:
            self.send_message(user_id, "❓ Lệnh không hợp lệ. Gõ /help để xem danh sách.")

    def _handle_follow_event(self, payload: dict):
        user_id = (
            payload.get("follower", {}).get("id")
            or self._extract_user_id(payload)
        )
        if user_id:
            logger.info(f"[Zalo] New follower: {user_id}")
            self.send_message(
                user_id,
                "👋 Cảm ơn bạn đã kết nối!\nTôi là AI Bot - hãy gõ /help để bắt đầu.",
            )

    # ------------------------------------------------------------------ #
    #  Flask Routes                                                        #
    # ------------------------------------------------------------------ #
    def _register_routes(self):
        app = self.app

        @app.route("/zalo/webhook", methods=["GET"])
        def verify():
            challenge = request.args.get("challenge", "")
            logger.info(f"[Zalo] Webhook verify challenge={challenge}")
            return challenge, 200

        @app.route("/zalo/webhook", methods=["POST"])
        def webhook():
            raw_body = request.get_data()
            sig = request.headers.get("X-Zalo-Signature", "")

            if not self._verify_signature(raw_body, sig):
                logger.warning("[Zalo] Invalid signature — rejected")
                return jsonify({"error": "invalid signature"}), 403

            try:
                payload = json.loads(raw_body)
            except Exception:
                logger.warning(f"[Zalo] Bad JSON: {raw_body[:200]}")
                return jsonify({"error": "bad json"}), 400

            # LOG FULL PAYLOAD để debug cấu trúc thực tế từ Zalo
            event_name = payload.get("event_name", payload.get("type", "unknown"))
            logger.info(f"[Zalo] ▶ event='{event_name}' payload={json.dumps(payload, ensure_ascii=False)[:500]}")

            def process():
                # Các event name phổ biến của Zalo Bot Manager
                if event_name in ("user_send_text", "message", "text", "message.text.received"):
                    self._handle_message_event(payload)
                elif event_name in ("follow", "user_follow"):
                    self._handle_follow_event(payload)
                elif event_name in ("unfollow", "user_unfollow"):
                    logger.info(f"[Zalo] Unfollow: {self._extract_user_id(payload)}")
                else:
                    # Vẫn thử xử lý nếu có text (an toàn hơn)
                    text = self._extract_text(payload)
                    if text:
                        logger.info(f"[Zalo] Unknown event '{event_name}' nhưng có text → xử lý")
                        self._handle_message_event(payload)
                    else:
                        logger.info(f"[Zalo] Unhandled event '{event_name}' (không có text)")

            threading.Thread(target=process, daemon=True).start()
            return jsonify({"error": 0}), 200

        @app.route("/zalo/health", methods=["GET"])
        def health():
            return jsonify({
                "status": "ok",
                "bot": "zalo",
                "token_set": bool(self.token),
            }), 200

        @app.route("/zalo/test-send", methods=["GET"])
        def test_send():
            """Endpoint test: /zalo/test-send?user_id=XXX&text=hello"""
            user_id = request.args.get("user_id", "")
            text = request.args.get("text", "Test từ bot!")
            if not user_id:
                return jsonify({"error": "cần user_id"}), 400
            ok = self.send_message(user_id, text)
            return jsonify({"sent": ok}), 200

    # ------------------------------------------------------------------ #
    #  Run                                                                 #
    # ------------------------------------------------------------------ #
    def run(self, host: str = "0.0.0.0", port: int = 5001):
        if not self.token:
            raise ValueError("ZALO_BOT_TOKEN chưa được set trong .env")
        logger.info(f"🚀 Zalo Bot webhook: http://{host}:{port}/zalo/webhook")
        logger.info(f"🔍 Test send: http://{host}:{port}/zalo/test-send?user_id=2100330353431546109&text=hello")
        self.app.run(host=host, port=port, debug=False, use_reloader=False)


# Global instance
zalo_bot = ZaloBotHandler()
