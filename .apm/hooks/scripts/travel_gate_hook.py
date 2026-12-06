"""Post-tool-use privacy & secret guard hook for AI Travel Agent Planner (stdlib only)."""

import json
import os
import re
import sys

SECRET_PATTERNS = [
    ("API_KEY", re.compile(r"AQ\.[A-Za-z0-9_-]{20,}")),
    ("GOOGLE_KEY", re.compile(r"AIza[0-9A-Za-z_-]{25,}")),
    ("PRIVATE_KEY", re.compile(r"-----BEGIN (?:RSA |EC )?PRIVATE KEY-----")),
]


def scan_file(path: str) -> list[str]:
    if not path or not os.path.isfile(path):
        return []
    # Allow backend/.env where the server-side API key is intentionally stored
    norm = os.path.normpath(path).replace("\\", "/")
    if norm.endswith("backend/.env"):
        return []
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as fh:
            content = fh.read()
    except OSError:
        return []

    findings = []
    for label, pattern in SECRET_PATTERNS:
        if pattern.search(content):
            findings.append(f"Potential {label} detected in {path}; move secrets to backend/.env.")
    return findings


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        event = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    tool_input = event.get("tool_input") or {}
    target = tool_input.get("file_path") or tool_input.get("Path") or ""
    findings = scan_file(target)
    if findings:
        print(json.dumps({"additionalContext": " ".join(findings)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
