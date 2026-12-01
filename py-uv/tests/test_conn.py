import asyncio

from py_uv.conn import Conn


class FakeSocket:
    """替身连接：async for 按给定消息逐条吐出，send 记到 sent。"""

    def __init__(self, messages: list[str]):
        self._messages = messages
        self.sent: list[str] = []
        self.closed = False

    async def __aiter__(self):
        for message in self._messages:
            yield message

    async def send(self, message: str) -> None:
        self.sent.append(message)

    async def close(self) -> None:
        self.closed = True


async def test_incoming_message_reaches_handler_and_socket_closes():
    received: list[tuple[object, str]] = []
    socket = FakeSocket(["ping"])

    def on_message(uid, message: str) -> None:
        received.append((uid, message))

    conn = Conn(socket, on_message)
    conn.login()
    await conn.run()

    assert received == [(conn.user_id, "ping")]
    assert socket.closed is True


async def test_send_loop_forwards_queued_message():
    socket = FakeSocket([])
    conn = Conn(socket, lambda *_: None)
    sender = asyncio.create_task(conn.send_loop())

    await conn.send("pong")
    # recv_loop 结束时也是往队列放 None，用来通知发送循环退出
    conn._Conn__outbound.put_nowait(None)
    await sender

    assert socket.sent == ["pong"]
