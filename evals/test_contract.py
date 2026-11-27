#!/usr/bin/env python3
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class SkillContractTests(unittest.TestCase):
    def test_task_end_two_approval_boundaries(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        self.assertIn("## Task-End Skill Improvement Review", skill)
        self.assertIn("Skill 改进待审", skill)
        self.assertIn("explicit item IDs", skill)
        self.assertIn("isolated candidate", skill)
        self.assertIn("Show the verified diff", skill)
        self.assertIn("Candidate approval does not authorize merge, publication, catalog adoption, or runtime projection", skill)
        self.assertEqual(manifest["skillops"]["approval_mode"], "per_item")
        self.assertEqual(manifest["skillops"]["candidate_change"], "after_user_approval")
        self.assertEqual(manifest["skillops"]["canonical_change"], "after_verified_candidate_approval")

    def test_runtime_does_not_depend_on_other_skills(self) -> None:
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        self.assertFalse(manifest["namoo_defaults"]["external_skill_runtime_dependencies"])
        for script in (ROOT / "scripts").glob("*.py"):
            text = script.read_text(encoding="utf-8")
            self.assertNotIn("/skills/lieflat-charts", text)
            self.assertNotIn("/skills/archify", text)
            self.assertNotIn("/skills/baoyu-design", text)
            self.assertNotIn("/skills/namoo-image-upload", text)
            self.assertNotIn("/skills/namoo-quickshare", text)

    def test_single_entrypoint_and_resources(self) -> None:
        self.assertEqual([path.relative_to(ROOT) for path in ROOT.rglob("SKILL.md")], [Path("SKILL.md")])
        for relative in ("assets/report.css", "assets/report.js", "templates/base.html", "scripts/build_report.py", "scripts/check_report.py"):
            self.assertTrue((ROOT / relative).is_file(), relative)


if __name__ == "__main__":
    unittest.main()
