#!/usr/bin/env python3
"""Sanity-check the MCP servers an environment starts.

Does not start a server. A local server is a file check. A remote server is one
HTTP request. The report is var/mcp-watch/latest.json.
"""

from __future__ import annotations

import getpass
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

HARNESS = Path("/Users/ori/Documents/cursor-pa-harness")
USERS = HARNESS / "users"
REPORT = HARNESS / "var" / "mcp-watch" / "latest.json"
TIMEOUT = 5
ANSWERED = {400, 401, 403, 405, 406}


def now() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def env_file() -> tuple[str, Path]:
    user = getpass.getuser()
    path = USERS / user / "envs" / "personal" / "mcp.json"
    return f"{user}/personal", path


def check_command(command: str) -> dict:
    path = Path(command)
    if not path.is_file():
        return {"status": "fail", "detail": f"missing {command}"}
    if not path.stat().st_mode & 0o111:
        return {"status": "fail", "detail": f"not executable {command}"}
    if path.suffix == ".sh" or path.name.endswith(".sh"):
        result = subprocess.run(
            ["bash", "-n", str(path)],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if result.returncode != 0:
            detail = (result.stderr or "syntax error").strip().splitlines()[-1]
            return {"status": "fail", "detail": detail}
    return {"status": "ok", "detail": "command file is present"}


def check_url(url: str, headers: dict) -> dict:
    command = [
        "curl",
        "-sS",
        "-o",
        "/dev/null",
        "-w",
        "%{http_code}",
        "--max-time",
        str(TIMEOUT),
        "-H",
        "Accept: application/json, text/event-stream",
    ]
    for key, value in headers.items():
        if isinstance(value, str) and "${" not in value:
            command.extend(["-H", f"{key}: {value}"])
    command.append(url)
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=TIMEOUT + 2)
    except subprocess.TimeoutExpired:
        return {"status": "fail", "detail": "timed out"}
    if result.returncode != 0:
        detail = (result.stderr or "connection failed").strip().splitlines()[-1]
        return {"status": "fail", "detail": detail}
    try:
        code = int(result.stdout.strip() or "0")
    except ValueError:
        return {"status": "fail", "detail": "no HTTP status"}
    if code == 0:
        return {"status": "fail", "detail": "no HTTP response"}
    if code in {401, 403}:
        return {"status": "auth", "detail": f"HTTP {code}, sign-in required"}
    if 200 <= code < 400 or code in ANSWERED:
        return {"status": "ok", "detail": f"HTTP {code}"}
    return {"status": "fail", "detail": f"HTTP {code}"}


def check_server(name: str, entry: dict) -> dict:
    if entry.get("command"):
        result = check_command(entry["command"])
        result["kind"] = "command"
    elif entry.get("url"):
        headers = entry.get("headers") or {}
        result = check_url(entry["url"], headers)
        result["kind"] = "url"
    else:
        result = {"status": "fail", "kind": "unknown", "detail": "no command or url"}
    result["id"] = name
    return result


def main() -> None:
    environment, path = env_file()
    servers: list[dict] = []
    if not path.is_file():
        servers.append(
            {
                "id": environment,
                "kind": "config",
                "status": "fail",
                "detail": f"missing {path}",
            }
        )
    else:
        data = json.loads(path.read_text())
        for name, entry in (data.get("mcpServers") or {}).items():
            servers.append(check_server(name, entry))

    report = {
        "checked_at": now(),
        "interval_seconds": 300,
        "environment": environment,
        "servers": servers,
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    temporary = REPORT.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(report, indent=2) + "\n")
    temporary.replace(REPORT)


if __name__ == "__main__":
    main()
