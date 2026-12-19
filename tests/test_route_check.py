from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import unittest

PACKAGE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("workflow_route_check", PACKAGE / "dev/route_check.py")
route = importlib.util.module_from_spec(spec)
spec.loader.exec_module(route)


class RouteCheckTest(unittest.TestCase):
    def test_normalize_keeps_reference_names(self):
        got = route.normalize(["references/frame.md", "prove.md", "skills/web-mandarin/web-mandarin.md", "SKILL.md", "report"])
        self.assertEqual(got, ["frame", "prove", "report", "web-mandarin"])

    def test_score_splits_missed_and_extra(self):
        case = {"expect": ["frame"], "ok": ["report"]}
        self.assertEqual(route.score(case, ["report", "prove"]), {"missed": ["frame"], "extra": ["prove"]})

    def test_prompt_never_carries_expectations(self):
        cases = json.loads((PACKAGE / "dev/route_cases.json").read_text(encoding="utf-8"))["cases"]
        prompt = route.PROMPT.format(skill="", text=cases[0]["text"])
        self.assertNotIn('"expect"', prompt)
        self.assertNotIn('"ok"', prompt)

    def test_cases_name_real_references(self):
        names = {p.stem for p in (PACKAGE / "references").glob("*.md")} | {"web-mandarin"}
        cases = json.loads((PACKAGE / "dev/route_cases.json").read_text(encoding="utf-8"))["cases"]
        ids = [c["id"] for c in cases]
        self.assertEqual(len(ids), len(set(ids)))
        for c in cases:
            self.assertFalse(set(c["expect"]) & set(c["ok"]), c["id"])
            self.assertLessEqual(set(c["expect"]) | set(c["ok"]), names, c["id"])


if __name__ == "__main__":
    unittest.main()
