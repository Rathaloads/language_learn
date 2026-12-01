import http

from py_uv import health_check


class FakeConnection:
    def respond(self, status, text):
        return status, text


class Request:
    def __init__(self, path: str):
        self.path = path


def test_healthz_returns_ok():
    status, body = health_check(FakeConnection(), Request("/healthz"))
    assert status == http.HTTPStatus.OK
    assert body == "OK\n"


def test_other_path_is_left_to_websocket_handshake():
    assert health_check(FakeConnection(), Request("/")) is None
