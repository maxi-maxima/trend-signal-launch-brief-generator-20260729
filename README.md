# Trend Signal Launch Brief Generator

Turns raw trend signals into a launch brief with pain points, why-now rationale, and candidate project directions.

## Pain point
Teams see trend snippets from GitHub, HN, Reddit, and Chinese communities but still struggle to turn them into an actionable project brief.

## Why now
Gemini CLI, MCP ecosystem growth, CLI-vs-MCP cost debates, and agent safety discussions all point to a noisy discovery phase that needs better synthesis.

## What it does
- Reads a local example file or standard input.
- Produces deterministic output without external API calls.
- Fits CI, cron jobs, and AI-agent workflows.

## Install
```bash
python -m venv .venv
. .venv/Scripts/activate  # Git Bash on Windows
pip install -e .
```

No third-party runtime dependency is required.

## Run
```bash
python trend_signal_launch_brief_generator.py examples/input.txt
python -m unittest discover -s tests -v
```

## Example input
```json
[
  "Gemini CLI is an open-source AI agent for the terminal",
  "HN discussion: MCP vs CLI token cost",
  "Chinese community: MCP and Skills stack guidance"
]
```

## Example output
```text
## Dominant themes
- terminal-first AI agents
- token cost discipline
- MCP integration pressure
```

## Roadmap
- Add GitHub API ingest.
- Add auto-tagging for more communities.
- Export Markdown and JSON briefs for publishing pipelines.

## License
MIT
