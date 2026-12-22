"""Validated /run payloads: nothing unchecked reaches the disk or the process."""

import json
import re
from dataclasses import dataclass

from . import InvalidRequest

MODES = ("pytest", "expression")
ALLOWED_ENV = ("PART",)
PATH_FORMAT = re.compile(r"\A[A-Za-z0-9_-]+(/[A-Za-z0-9_-]+)*\.py\Z")
ENV_VALUE = re.compile(r"\A[\w.-]{0,32}\Z")
EXPRESSION_FILES = ("answer.py", "expected.py")
MAX_FILES = 16
MAX_FILE_BYTES = 200_000
TIMEOUT_RANGE = (1, 10)
DEFAULT_TIMEOUT = 5


@dataclass(frozen=True)
class RunRequest:
    mode: str
    files: dict
    env: dict
    timeout_s: int
    entry: str | None

    @classmethod
    def parse(cls, body: bytes) -> "RunRequest":
        """Builds a request from a raw JSON body, raising InvalidRequest."""
        try:
            payload = json.loads(body)
        except (ValueError, UnicodeDecodeError):
            raise InvalidRequest("body is not valid JSON") from None
        if not isinstance(payload, dict):
            raise InvalidRequest("payload must be an object")
        return cls.from_payload(payload)

    @classmethod
    def from_payload(cls, payload: dict) -> "RunRequest":
        """Builds a request from decoded JSON, raising InvalidRequest."""
        mode = _check_mode(payload.get("mode"))
        files = _check_files(payload.get("files"))
        return cls(mode=mode, files=files, env=_check_env(payload.get("env") or {}),
                   timeout_s=_check_timeout(payload.get("timeout_s")),
                   entry=_check_entry(mode, files, payload.get("entry")))


def _check_mode(mode):
    if mode not in MODES:
        raise InvalidRequest(f"mode must be one of {', '.join(MODES)}")
    return mode


def _check_files(files):
    if not isinstance(files, dict) or not 1 <= len(files) <= MAX_FILES:
        raise InvalidRequest("files must be an object")
    for path, content in files.items():
        if not isinstance(path, str) or not PATH_FORMAT.match(path):
            raise InvalidRequest(f"bad file path: {path!r}")
        if not isinstance(content, str):
            raise InvalidRequest(f"file {path} must be a string")
        if len(content.encode()) > MAX_FILE_BYTES:
            raise InvalidRequest(f"file {path} is too large")
    return files


def _check_env(env):
    if not isinstance(env, dict):
        raise InvalidRequest("env must be an object")
    for key, value in env.items():
        if key not in ALLOWED_ENV:
            raise InvalidRequest(f"env {key} is not allowed")
        if not ENV_VALUE.match(str(value)):
            raise InvalidRequest(f"env {key} must be a short scalar")
    return {key: str(value) for key, value in env.items()}


def _check_timeout(value):
    if value is None:
        return DEFAULT_TIMEOUT
    if isinstance(value, bool) or not isinstance(value, int):
        raise InvalidRequest("timeout_s must be an integer")
    low, high = TIMEOUT_RANGE
    return max(low, min(high, value))


def _check_entry(mode, files, entry):
    if mode == "expression":
        missing = [name for name in EXPRESSION_FILES if name not in files]
        if missing:
            raise InvalidRequest(f"expression mode needs {', '.join(missing)}")
        return None
    if entry not in files:
        raise InvalidRequest("entry must name one of the files")
    return entry
