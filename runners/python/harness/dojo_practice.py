"""Practice check for best-practice lessons: ruff rules plus AST checks.

Reads the lesson's rules from .dojo-practice.json (written by the runner, not
by the learner) and writes {"violations": [...]} to DOJO_RESULT_PATH. It only
parses the learner's file; it never imports or executes it. The runner runs
this before the behavior tests, so learner code has not run yet either.
"""

import ast
import json
import os
import subprocess
import sys

from practice_checks import run_checks

RESULT_PATH = os.environ.pop("DOJO_RESULT_PATH")
CONFIG_PATH = ".dojo-practice.json"
TARGET_VERSION = "py312"


def ruff_violations(config: dict) -> list[dict]:
    if not config["ruff"]:
        return []
    command = [sys.executable, "-m", "ruff", "check", "--isolated", "--no-cache", "--quiet",
               "--output-format", "json", "--target-version", TARGET_VERSION,
               "--select", ",".join(config["ruff"]), config["target"]]
    if config.get("preview"):
        command.append("--preview")
    if config.get("line_length"):
        command += ["--line-length", str(config["line_length"])]
    # One thread: ruff's thread pool would otherwise count against RLIMIT_NPROC.
    result = subprocess.run(command, capture_output=True, text=True, env={**os.environ, "RAYON_NUM_THREADS": "1"})
    if result.returncode not in (0, 1):
        raise RuntimeError(f"ruff failed: {result.stderr.strip()[:500]}")
    return [{"rule": d["code"], "line": d["location"]["row"], "message": d["message"]}
            for d in json.loads(result.stdout or "[]")]


def explained(violation: dict, explain: dict) -> dict:
    return {**violation, "explanation": explain.get(violation["rule"], violation["message"])}


def write(verdict: dict) -> None:
    with open(RESULT_PATH, "w") as handle:
        json.dump(verdict, handle)


def main() -> None:
    with open(CONFIG_PATH) as handle:
        config = json.load(handle)
    with open(config["target"]) as handle:
        source = handle.read()
    try:
        tree = ast.parse(source, config["target"])
    except SyntaxError as error:
        return write({"error": f"SyntaxError: {error.msg} (line {error.lineno})"})
    found = ruff_violations(config) + run_checks(tree, config["ast"])
    found.sort(key=lambda v: (v["line"], v["rule"]))
    write({"violations": [explained(v, config.get("explain", {})) for v in found]})


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # noqa: BLE001 - report harness problems as an error verdict
        write({"error": f"{type(error).__name__}: {error}"})
