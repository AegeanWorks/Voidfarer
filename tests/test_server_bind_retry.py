"""An ephemeral bind survives a transient Windows socket refusal (ADR-487)."""

from __future__ import annotations

import socket
import unittest
from unittest import mock

from voidfarer.server import ThreadedHTTPServer


class _FlakyBindSocket(socket.socket):
    """A listening socket whose bind refuses the first ``failures`` attempts."""

    failures = 0
    calls = 0

    def bind(self, address):
        type(self).calls += 1
        if type(self).failures > 0:
            type(self).failures -= 1
            raise PermissionError(13, "Access is denied", None, 10013)
        return super().bind(address)


class BindRetryTest(unittest.TestCase):
    def _server(self, address):
        return ThreadedHTTPServer(address, mock.Mock())

    def setUp(self):
        # The production pause only spaces out real retries; tests skip the wait.
        patcher = mock.patch.object(ThreadedHTTPServer, "BIND_RETRY_SECONDS", 0)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_an_ephemeral_bind_retries_a_socket_refusal(self):
        _FlakyBindSocket.failures = 2
        _FlakyBindSocket.calls = 0
        with mock.patch("socketserver.socket.socket", _FlakyBindSocket):
            server = self._server(("127.0.0.1", 0))
            try:
                self.assertGreater(server.server_port, 0)
            finally:
                server.server_close()
        self.assertEqual(_FlakyBindSocket.calls, 3, "two refusals then one successful bind")

    def test_a_fixed_port_is_not_retried(self):
        _FlakyBindSocket.failures = 1
        _FlakyBindSocket.calls = 0
        with mock.patch("socketserver.socket.socket", _FlakyBindSocket):
            with self.assertRaises(PermissionError):
                self._server(("127.0.0.1", 54321))
        self.assertEqual(_FlakyBindSocket.calls, 1,
                         "a fixed port gets one attempt because a retry cannot free it")

    def test_a_persistent_refusal_still_raises(self):
        _FlakyBindSocket.failures = 99
        _FlakyBindSocket.calls = 0
        with mock.patch("socketserver.socket.socket", _FlakyBindSocket):
            with self.assertRaises(PermissionError):
                self._server(("127.0.0.1", 0))
        self.assertEqual(_FlakyBindSocket.calls, ThreadedHTTPServer.BIND_ATTEMPTS)


if __name__ == "__main__":
    unittest.main()
