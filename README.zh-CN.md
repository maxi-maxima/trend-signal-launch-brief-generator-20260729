# 趋势信号发布简报生成器

Turns raw trend signals into a launch brief with pain points, why-now rationale, and candidate project directions.

## 解决的痛点
Teams see trend snippets from GitHub, HN, Reddit, and Chinese communities but still struggle to turn them into an actionable project brief.

## 为什么现在值得做
Gemini CLI, MCP ecosystem growth, CLI-vs-MCP cost debates, and agent safety discussions all point to a noisy discovery phase that needs better synthesis.

## 功能
- 读取本地示例文件或标准输入。
- 不调用外部 API，输出稳定可复现。
- 适合 CI、cron、AI agent 工作流和交接场景。

## 安装
```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows Git Bash
pip install -e .
```

## 运行
```bash
python trend_signal_launch_brief_generator.py examples/input.txt
python -m unittest discover -s tests -v
```

## 示例输入
```json
[
  "Gemini CLI is an open-source AI agent for the terminal",
  "HN discussion: MCP vs CLI token cost",
  "Chinese community: MCP and Skills stack guidance"
]
```

## 示例输出
```text
## Dominant themes
- terminal-first AI agents
- token cost discipline
- MCP integration pressure
```

## 路线图
- Add GitHub API ingest.
- Add auto-tagging for more communities.
- Export Markdown and JSON briefs for publishing pipelines.

## 许可证
MIT
