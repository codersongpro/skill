import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals/routing"))
from report import score
from run_routing import route


class RoutingEvaluationTests(unittest.TestCase):
    def test_cli_errors_do_not_count_as_negative_hits(self):
        with patch("run_routing.subprocess.run",
                   return_value=subprocess.CompletedProcess(["claude"], 1, "", "provider error")):
            row = route("안녕하세요", "sonnet", ".")
        self.assertEqual(row["status"], "error")
        with TemporaryDirectory() as temp:
            data = Path(temp) / "results.jsonl"
            data.write_text(json.dumps({**row, "expected": "none", "accept": "", "type": "negative"}))
            scored = score(data)
        self.assertEqual(scored["errors"], 1)
        self.assertEqual(scored["neg_ok"], 0)

    def test_first_dispatch_and_token_usage_are_retained_at_the_one_turn_limit(self):
        events = [
            {"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "Skill", "input": {"skill": "skill:dev-review"}},
            ]}},
            {"type": "result", "subtype": "error_max_turns", "is_error": True,
             "total_cost_usd": 0.01,
             "usage": {"input_tokens": 200, "cache_read_input_tokens": 80, "output_tokens": 30}},
        ]
        stdout = "\n".join(json.dumps(event) for event in events)
        with patch("run_routing.subprocess.run",
                   return_value=subprocess.CompletedProcess(["claude"], 1, stdout, "")):
            row = route("수정 사항을 리뷰하기 좋게 정리해줘", "sonnet", ".")
        self.assertEqual(row["status"], "ok")
        self.assertEqual(row["chosen"], "dev-review")
        self.assertEqual(row["usage"], {"input_tokens": 200, "cache_read_input_tokens": 80, "output_tokens": 30})
