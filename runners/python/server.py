"""Entry point: python server.py --host 0.0.0.0 --port 9292"""

import argparse
import sys

from dojo_runner import sandboxed
from dojo_runner.app import build_server

BANNER = """{bar}
!! DOJO PYTHON RUNNER: NOT SANDBOXED (dev only)
!! Code runs as YOUR user on THIS machine with only rlimits and a
!! timeout. No read-only filesystem, no network isolation. Use
!! `docker compose up` for the hardened runner.
{bar}""".format(bar="!" * 72)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=9393)
    args = parser.parse_args()
    if not sandboxed():
        print(BANNER, file=sys.stderr, flush=True)
    server = build_server(args.host, args.port)
    print(f"dojo python runner listening on http://{args.host}:{args.port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
