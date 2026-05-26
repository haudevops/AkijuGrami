from flask import Flask, request, jsonify
from flask_cors import CORS
from config import get_config
from config.logger import get_logger
from ai_core.chatbot import chatbot

logger = get_logger(__name__)
config = get_config()

app = Flask(__name__)
CORS(app)

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "online",
        "service": "AI Chatbot API",
        "version": "1.0.0"
    }), 200

@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat endpoint"""
    try:
        data = request.json
        user_id = data.get('user_id', 'anonymous')
        message = data.get('message', '')
        
        if not message:
            return jsonify({"error": "Message is required"}), 400
        
        response = chatbot.process_message(user_id, message)
        
        return jsonify({
            "user_id": user_id,
            "user_message": message,
            "bot_response": response
        }), 200
    
    except Exception as e:
        logger.error(f"Chat error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get conversation history"""
    try:
        user_id = request.args.get('user_id', 'anonymous')
        limit = int(request.args.get('limit', 10))
        
        history = chatbot.get_conversation_history(user_id, limit)
        
        return jsonify({
            "user_id": user_id,
            "history": [
                {
                    "user_message": msg[0],
                    "bot_response": msg[1],
                    "timestamp": msg[2]
                }
                for msg in history
            ]
        }), 200
    
    except Exception as e:
        logger.error(f"History error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/learn', methods=['POST'])
def learn():
    """Learn new knowledge"""
    try:
        data = request.json
        keyword = data.get('keyword', '')
        response = data.get('response', '')
        
        if not keyword or not response:
            return jsonify({"error": "keyword and response are required"}), 400
        
        chatbot.learn(keyword, response)
        
        return jsonify({
            "status": "learned",
            "keyword": keyword
        }), 200
    
    except Exception as e:
        logger.error(f"Learn error: {e}")
        return jsonify({"error": str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    logger.info(f"Starting API Server on {config.API_HOST}:{config.API_PORT}")
    app.run(host=config.API_HOST, port=config.API_PORT, debug=config.DEBUG)
