import asyncio
import uuid

from websockets import ServerConnection
from websockets.exceptions import ConnectionClosed

from .framework.logger import logger


class Conn:
    def __init__(self, connection: ServerConnection, handler):
        self.__connection = connection
        self.user_id = None
        self.__handler = handler
        # None 表示接收已结束，发送循环看到后退出
        self.__outbound: asyncio.Queue[str | None] = asyncio.Queue()

    def login(self):
        self.user_id = uuid.uuid4()

    async def send(self, message: str):
        """业务侧发消息只入队，真正写 socket 的只有 send_loop。"""
        await self.__outbound.put(message)

    async def recv_loop(self):
        """只负责收。要回复时调用 send，不直接写连接。"""
        try:
            async for message in self.__connection:
                text = message if isinstance(message, str) else message.decode()
                self.__handler(self.user_id, text)
        except ConnectionClosed:
            logger.info(f"recv closed {self.user_id}")
        finally:
            self.__outbound.put_nowait(None)

    async def send_loop(self):
        """只负责发。从队列取出一条就写一条。"""
        try:
            while True:
                message = await self.__outbound.get()
                if message is None:
                    break
                logger.info(f"send {self.user_id}: {message}")
                await self.__connection.send(message)
        except ConnectionClosed:
            logger.info(f"send closed {self.user_id}")

    async def run(self):
        recv_task = asyncio.create_task(self.recv_loop())
        send_task = asyncio.create_task(self.send_loop())
        try:
            await asyncio.gather(recv_task, send_task)
        finally:
            for task in (recv_task, send_task):
                if not task.done():
                    task.cancel()
            await asyncio.gather(recv_task, send_task, return_exceptions=True)
            await self.close()

    async def close(self):
        await self.__connection.close()
