import logging
import colorlog
from config import get_config

config = get_config()

class Logger:
    """Centralized Logging System"""
    
    @staticmethod
    def setup_logger(name: str) -> logging.Logger:
        """Thiết lập logger với màu sắc"""
        
        logger = logging.getLogger(name)
        logger.setLevel(config.LOG_LEVEL)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = colorlog.ColoredFormatter(
                '%(log_color)s[%(levelname)-8s]%(reset)s %(asctime)s - %(name)s - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S',
                log_colors={
                    'DEBUG': 'cyan',
                    'INFO': 'green',
                    'WARNING': 'yellow',
                    'ERROR': 'red',
                    'CRITICAL': 'red,bg_white',
                }
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger

def get_logger(name: str) -> logging.Logger:
    """Lấy logger instance"""
    return Logger.setup_logger(name)
