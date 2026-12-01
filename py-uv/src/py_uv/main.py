from py_uv.framework import logger
from py_uv.service import GatewayServer
# from py_uv.model import User


def main() -> None:
    logger.info("Hello, Python!")
    GatewayServer.init()
    GatewayServer.instance().start()
    # User.create_user(name="panda", email="panda@email.com", password="123456")
    
    
if __name__ == "__main__":
    main()