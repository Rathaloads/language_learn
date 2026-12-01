import sys
import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logger(name: str, filename: str):
    """
    日志配置器
    
    Args:
        name: 日志器名称
        filename: 日志文件名
        level: 日志级别
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    formatter = logging.Formatter("[%(asctime)s] [%(name)s] [%(levelname)s]: %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    
    logger.handlers.clear()
    
    #处理终端
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.DEBUG)
    
    # 处理文件
    if not os.path.exists(os.path.dirname(filename)):
        os.makedirs(os.path.dirname(filename))
    
    file_handler = RotatingFileHandler(filename, maxBytes=1024*1024*10, backupCount=5, encoding="utf-8")
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.INFO)
    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger
    

logger = setup_logger("py_uv", "logs/log.log")