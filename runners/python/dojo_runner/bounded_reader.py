"""Drains a pipe on a thread, keeping only the first `limit` bytes.

It keeps reading (and discarding) so a chatty child never blocks on a full pipe.
"""

import os
import threading

CHUNK = 16 * 1024


class BoundedReader:
    def __init__(self, stream, limit: int):
        self._stream = stream
        self._limit = limit
        self._kept = bytearray()
        self._dropped = 0
        self._thread = threading.Thread(target=self._drain, daemon=True)

    def start(self) -> "BoundedReader":
        self._thread.start()
        return self

    def value(self, wait_s: float = 2) -> str:
        """What was kept, with a marker if output was truncated."""
        self._thread.join(wait_s)
        self._stream.close()
        text = self._kept.decode("utf-8", errors="replace")
        return text if not self._dropped else f"{text}\n...[output truncated: {self._dropped} more bytes]"

    def _drain(self) -> None:
        fd = self._stream.fileno()
        try:
            while chunk := os.read(fd, CHUNK):
                room = self._limit - len(self._kept)
                self._kept += chunk[:max(room, 0)]
                self._dropped += max(len(chunk) - max(room, 0), 0)
        except (OSError, ValueError):
            pass
