from py_uv import logger

class MessageHandler:
    def __init__(self):
        pass
    
    def on_message(self, uid: str, message: str):
        logger.info(f"received message: {message} from {uid}")
        