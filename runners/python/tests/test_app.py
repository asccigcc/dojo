import json
import threading
import urllib.error
import urllib.request

import pytest
from payloads import expression_payload_for as expression_payload

from dojo_runner.app import build_server


@pytest.fixture(scope="module")
def base_url():
    server = build_server("127.0.0.1", 0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()


def request(url, body=None):
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def test_health_reports_language_and_sandbox_flag(base_url):
    assert request(f"{base_url}/health") == (200, {"status": "ok", "language": "python", "sandboxed": False})


def test_runs_a_payload_over_http(base_url):
    status, body = request(f"{base_url}/run", json.dumps(expression_payload("sorted(NUMS)")).encode())
    assert (status, body["status"]) == (200, "passed")


def test_invalid_payloads_are_422(base_url):
    assert request(f"{base_url}/run", b"{}")[0] == 422


def test_unknown_routes_are_404(base_url):
    assert request(f"{base_url}/nope")[0] == 404
