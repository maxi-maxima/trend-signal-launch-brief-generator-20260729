from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

THEME_RULES = {
    "terminal-first AI agents": ["cli", "terminal", "agent", "shell"],
    "token cost discipline": ["token", "cost", "budget", "price", "cheap"],
    "MCP integration pressure": ["mcp", "tool", "schema", "server", "protocol"],
    "code review automation": ["review", "pr", "pull request", "diff", "comment"],
    "security and redaction": ["secret", "token", "redact", "pii", "cookie", "privacy"],
    "content and media tooling": ["video", "image", "audio", "clip", "screen", "media"],
}

def parse_signals(raw: str) -> list[str]:
    raw = raw.strip()
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        data = None
    if isinstance(data, list):
        return [str(item).strip() for item in data if str(item).strip()]
    if isinstance(data, dict):
        values: list[str] = []
        for value in data.values():
            if isinstance(value, list):
                values.extend(str(item).strip() for item in value if str(item).strip())
            elif isinstance(value, str) and value.strip():
                values.append(value.strip())
        return values
    return [line.strip() for line in raw.splitlines() if line.strip()]

def classify(signals: list[str]) -> tuple[list[tuple[str, int]], list[str]]:
    counter: Counter[str] = Counter()
    for signal in signals:
        lower = signal.lower()
        for theme, keywords in THEME_RULES.items():
            if any(keyword in lower for keyword in keywords):
                counter[theme] += 1
    dominant = counter.most_common()
    if not dominant:
        dominant = [("general developer tooling", len(signals))]
    return dominant, [theme for theme, _ in dominant[:3]]

def build_brief(signals: list[str]) -> dict:
    dominant, candidates = classify(signals)
    return {
        "signal_count": len(signals),
        "themes": [theme for theme, _ in dominant],
        "top_themes": dominant[:3],
        "project_directions": candidates,
    }

def render_markdown(signals: list[str], summary: dict) -> str:
    lines = ["# Trend Signal Launch Brief", "", "## Raw signals"]
    lines.extend(f"- {signal}" for signal in signals)
    lines.extend(["", "## Dominant themes"])
    for theme, count in summary["top_themes"]:
        lines.append(f"- {theme} ({count})")
    lines.extend(["", "## Why now", "- The signal mix shows terminal-first agent workflows, MCP pressure, and cost-sensitive automation.", "- Developers are actively comparing CLI, MCP, and agent-driven approaches in public discussions.", "", "## Candidate project directions"])
    for direction in summary["project_directions"]:
        lines.append(f"- Build a focused utility around {direction}.")
    return "\n".join(lines)

def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a launch brief from trend signals.")
    parser.add_argument("path", nargs="?", help="text, json, or a file path containing signals")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of markdown")
    args = parser.parse_args()
    if args.path:
        candidate = Path(args.path)
        raw = candidate.read_text(encoding="utf-8") if candidate.exists() else args.path
    else:
        import sys
        raw = sys.stdin.read()
    signals = parse_signals(raw)
    summary = build_brief(signals)
    print(json.dumps({"signals": signals, **summary}, ensure_ascii=False, indent=2) if args.json else render_markdown(signals, summary))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
