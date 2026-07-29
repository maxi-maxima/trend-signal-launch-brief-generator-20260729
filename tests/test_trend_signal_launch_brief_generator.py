import unittest
from trend_signal_launch_brief_generator import parse_signals, build_brief, render_markdown

class TrendSignalLaunchBriefGeneratorTests(unittest.TestCase):
    def test_parse_signals_from_lines(self):
        self.assertEqual(parse_signals("alpha\n\n beta \n"), ["alpha", "beta"])
    def test_build_brief_detects_themes(self):
        summary = build_brief(["Gemini CLI is a terminal-first AI agent", "MCP tools add token cost pressure"])
        self.assertIn("terminal-first AI agents", summary["themes"])
        self.assertIn("MCP integration pressure", summary["themes"])
    def test_render_markdown_contains_sections(self):
        md = render_markdown(["CLI + MCP"], build_brief(["CLI + MCP"]))
        self.assertIn("## Raw signals", md)
        self.assertIn("## Candidate project directions", md)

if __name__ == "__main__":
    unittest.main()
