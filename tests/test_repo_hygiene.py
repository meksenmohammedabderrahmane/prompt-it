"""Repository hygiene tests for the prompt-it skill."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv"}


def repo_files() -> list[Path]:
    result: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        result.append(path)
    return sorted(result)


class RepoHygieneTests(unittest.TestCase):
    def test_no_em_or_en_dashes(self) -> None:
        offenders: list[str] = []
        text_exts = {".md", ".py", ".json", ".yml", ".yaml", ".txt", ".sh", ".ps1", ""}
        for path in repo_files():
            if path.suffix.lower() not in text_exts:
                continue
            text = path.read_text(encoding="utf-8")
            if "\u2014" in text or "\u2013" in text:
                offenders.append(str(path.relative_to(ROOT)))
        self.assertEqual(offenders, [], f"Found em/en dashes in: {offenders}")

    def test_skill_frontmatter(self) -> None:
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---", skill_text, re.DOTALL)
        self.assertIsNotNone(match, "SKILL.md must start with YAML frontmatter")
        frontmatter = match.group(1)
        self.assertIn("name: prompt-it", frontmatter)
        self.assertRegex(frontmatter, r"description:\s*\".+\"")
        self.assertIn("version:", frontmatter)

    def test_skill_stays_compact(self) -> None:
        skill_path = ROOT / "SKILL.md"
        size_bytes = skill_path.stat().st_size
        line_count = len(skill_path.read_text(encoding="utf-8").splitlines())
        self.assertLess(size_bytes, 12_000, f"SKILL.md too large ({size_bytes} bytes); move details to references/")
        self.assertLessEqual(line_count, 180, f"SKILL.md too long ({line_count} lines); keep progressive disclosure tight")

    def test_internal_markdown_links(self) -> None:
        broken: list[tuple[str, str]] = []
        for md_path in repo_files():
            if md_path.suffix != ".md":
                continue
            text = md_path.read_text(encoding="utf-8")
            # Strip fenced code blocks so regex/example brackets are ignored
            text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_file = target.split("#", 1)[0]
                if not (md_path.parent / target_file).exists():
                    broken.append((str(md_path.relative_to(ROOT)), target))
        self.assertEqual(broken, [], f"Broken internal links: {broken}")

    def test_eval_scenarios_schema(self) -> None:
        data = json.loads((ROOT / "evals" / "scenarios.json").read_text(encoding="utf-8"))
        self.assertIn("scenarios", data)
        self.assertGreaterEqual(len(data["scenarios"]), 5)
        for scenario in data["scenarios"]:
            for key in ("id", "mode", "baseline_prompt", "prompt_it_focus", "rubric"):
                self.assertIn(key, scenario)
            total = sum(item["points"] for item in scenario["rubric"])
            self.assertEqual(total, 100, f"Rubric points must sum to 100 for {scenario['id']}")


if __name__ == "__main__":
    unittest.main()
