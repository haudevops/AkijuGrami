from api import app
from config.logger import get_logger
from config import get_config

logger = get_logger(__name__)
config = get_config()

if __name__ == '__main__':
    logger.info(f"Starting API Server on {config.API_HOST}:{config.API_PORT}")
    app.run(host=config.API_HOST, port=config.API_PORT, debug=config.DEBUG)
