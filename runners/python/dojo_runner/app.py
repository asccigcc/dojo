"""HTTP endpoint: GET /health and POST /run. No other routes."""

import json
import socketserver
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import InvalidRequest, sandboxed
from .executor import Executor
from .run_request import RunRequest

MAX_BODY_BYTES = 1_000_000
# Same concurrency as the Ruby runner's two Puma threads.
RUN_SLOTS = threading.BoundedSemaphore(2)


class Handler(BaseHTTPRequestHandler):
    executor = Executor()
    server_version = "dojo-runner-python"

    def do_GET(self):  # noqa: N802 (http.server API)
        if self.path == "/health":
            return self._json(200, {"status": "ok", "language": "python", "sandboxed": sandboxed()})
        return self._json(404, {"error": "not found"})

    def do_POST(self):  # noqa: N802 (http.server API)
        if self.path != "/run":
            return self._json(404, {"error": "not found"})
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_BODY_BYTES:
            return self._json(413, {"error": "request too large"})
        return self._run(self.rfile.read(length))

    def _run(self, body: bytes):
        try:
            request = RunRequest.parse(body)
        except InvalidRequest as error:
            return self._json(422, {"error": str(error)})
        with RUN_SLOTS:
            return self._json(200, self.executor.call(request))

    def _json(self, status: int, body: dict):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):  # quieter than the default stderr spam
        pass


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def server_bind(self):
        # HTTPServer.server_bind does a reverse-DNS getfqdn() lookup that can
        # take many seconds; the name is never used.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]


def build_server(host: str, port: int) -> Server:
    return Server((host, port), Handler)
