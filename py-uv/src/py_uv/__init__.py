# import signal
# import asyncio
# import websockets
# import http
# from .conn import Conn
# from .logger import logger
# from .handler import MessageHandler
# from .database.mysqldb import init_mysql_db, mysql_db, close_mysql_db

# gateway = MessageHandler()
# conn_dict: dict[str, Conn] = {}


# async def handler_maessage(connection: websockets.ServerConnection):
#     conn = Conn(connection, gateway.on_message)
#     conn.login()
#     logger.info(f"connected: {conn.user_id}")
#     conn_dict[conn.user_id] = conn
#     await conn.run()
#     logger.info(f"disconnected: {conn.user_id}")
        
# def health_check(connection, request):
#     if request.path == "/healthz":
#         return connection.respond(http.HTTPStatus.OK, "OK\n")


# async def serve():
#     async with websockets.serve(handler_maessage, "0.0.0.0", 8765, process_request=health_check) as server:
#         loop = asyncio.get_running_loop()
#         await server.serve_forever()
        

# def main() -> None:
#     init_mysql_db(host="127.0.0.1", port=3306, user="dev", password="dev", database="language_learn")
#     logger.info("Server started")
#     try:
#         asyncio.run(serve())
#     except KeyboardInterrupt:
#         logger.info("Server stopped")
#         close_mysql_db()
#     except Exception as e:
#         logger.error(f"Server error: {e}")
#         close_mysql_db()
#     finally:
#         logger.info("Server stopped")
#         close_mysql_db()
    