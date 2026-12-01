#!/usr/bin/env python3
"""Map a project's .cursor/env value to that user's environment plugin folder.

Missing or empty `.cursor/env` means `personal`. A first line names another
environment (`tandemg`). A line `<user>/<env>` (`eti/shlosha-bonim`) also
overrides the Mac account. Otherwise the user is the logged-in Mac account.
"""

import getpass
import json
import sys
from pathlib import Path

USERS_ROOT = Path("/Users/ori/Documents/cursor-pa-harness/users")


def safe_segment(value: str) -> bool:
    return bool(value) and value not in {".", ".."} and "/" not in value and "\\" not in value


def main() -> None:
    raw = sys.stdin.read()
    try:
        data = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        data = {}

    users_root = USERS_ROOT.resolve()
    paths: list[str] = []
    seen: set[str] = set()
    for root in data.get("workspace_roots") or []:
        env_file = Path(root) / ".cursor" / "env"
        text = env_file.read_text().strip() if env_file.is_file() else ""
        line = text.splitlines()[0].strip() if text else ""
        if not line:
            user, env = getpass.getuser(), "personal"
        else:
            parts = line.split("/")
            if len(parts) == 1 and safe_segment(parts[0]):
                user, env = getpass.getuser(), parts[0]
            elif len(parts) == 2 and safe_segment(parts[0]) and safe_segment(parts[1]):
                user, env = parts
            else:
                continue
        target = (USERS_ROOT / user / "envs" / env).resolve()
        if users_root not in target.parents:
            continue
        if not (target / "mcp.json").is_file():
            continue
        folder = str(target)
        if folder in seen:
            continue
        seen.add(folder)
        paths.append(folder)

    json.dump({"pluginPaths": paths}, sys.stdout)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
