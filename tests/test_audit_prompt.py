"""Unit tests for scripts/audit_prompt.py."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "audit_prompt.py"
sys.path.insert(0, str(ROOT / "scripts"))

import audit_prompt as ap  # noqa: E402


def rules_of(text: str, mode: str = "auto") -> set[str]:
    result = ap.audit_prompt(text, mode=mode)
    return {item["rule"] for item in result["findings"]}


class AuditPromptTests(unittest.TestCase):
    def test_empty_prompt(self) -> None:
        result = ap.audit_prompt("   ")
        self.assertEqual(result["word_count"], 0)
        self.assertEqual([f["rule"] for f in result["findings"]], ["empty"])

    def test_mode_detection(self) -> None:
        self.assertEqual(ap.detect_mode("Extract bug reports as valid JSON."), "json")
        self.assertEqual(ap.detect_mode("Critique this draft and rate it out of 100."), "critique")
        self.assertEqual(ap.detect_mode("Make this parser 100x faster."), "ambitious")
        self.assertEqual(ap.detect_mode("Refactor the auth endpoint in this repo and add unit tests."), "coding")
        self.assertEqual(ap.detect_mode("Research peer-reviewed studies on creatine with URLs."), "research")
        self.assertEqual(ap.detect_mode("Write a blog post for founders."), "writing")
        self.assertEqual(ap.detect_mode("Hello world"), "general")

    def test_no_false_positive_for_audience_or_test_word(self) -> None:
        prompt = "This is a test for a thing I want done today with clear detail and no extra fluff at all."
        result = ap.audit_prompt(prompt)
        self.assertFalse(result["signals"]["has_audience"])
        self.assertFalse(result["signals"]["has_verification"])

    def test_leading_and_score_before_rubric(self) -> None:
        prompt = "I'm really proud of this idea. Don't you think it is great? Score it out of 100."
        found = rules_of(prompt)
        self.assertIn("leading-framing", found)
        self.assertIn("score-before-rubric", found)
        self.assertIn("missing-rubric", found)

    def test_clean_rubric_passes_scoring_check(self) -> None:
        prompt = (
            "Evaluate this plan neutrally using the rubric below.\n"
            "Answer YES or NO for each item first, then sum the total at the end.\n"
            "Do not give flattering praise.\n"
            "---\n"
            "Plan: Launch a small CLI tool for log triage.\n"
            "---"
        )
        found = rules_of(prompt, mode="critique")
        self.assertNotIn("leading-framing", found)
        self.assertNotIn("score-before-rubric", found)
        self.assertNotIn("missing-rubric", found)

    def test_missing_input_payload(self) -> None:
        prompt = "Please review the attached draft carefully and list three concrete fixes with no filler."
        found = rules_of(prompt)
        self.assertIn("missing-input-payload", found)

    def test_delimited_payload_clears_missing_input(self) -> None:
        prompt = (
            "Please review the attached draft carefully and list three concrete fixes with no filler.\n"
            "---\n"
            "Draft content goes here.\n"
            "---"
        )
        found = rules_of(prompt)
        self.assertNotIn("missing-input-payload", found)

    def test_coding_checks(self) -> None:
        short_coding = (
            "Implement caching across the catalog repo endpoint, wire up invalidation, "
            "handle Redis outages cleanly, and update every affected controller handler right now "
            "so responses stay fast under load."
        )
        found = rules_of(short_coding, mode="coding")
        self.assertIn("missing-verification", found)
        self.assertIn("missing-plan-gate", found)

        good_coding = (
            "Refactor src/api/catalog/ in this repo. Do not edit files yet: propose a short plan "
            "and wait for approval. Do not change public API shapes. After approval, run unit tests "
            "and benchmark latency before and after."
        )
        found_good = rules_of(good_coding, mode="coding")
        self.assertNotIn("missing-verification", found_good)
        self.assertNotIn("missing-plan-gate", found_good)

    def test_ambitious_requires_verification(self) -> None:
        weak = "Make this parser 100x faster right now by rethinking everything."
        self.assertIn("ambitious-without-verification", rules_of(weak))

        strong = (
            "Make this parser 100x faster without breaking output compatibility. "
            "Measure baseline timings first, then benchmark before and after and run unit tests."
        )
        self.assertNotIn("ambitious-without-verification", rules_of(strong))

    def test_writing_outline_and_slop_checks(self) -> None:
        prompt = (
            "Write a blog post about AI workflows \u2014 delve into how it is not just speed, "
            "it is about culture."
        )
        found = rules_of(prompt)
        self.assertIn("skipping-outline", found)
        self.assertIn("dash-style", found)
        self.assertIn("slop-words", found)
        self.assertIn("not-x-but-y", found)

    def test_bloat_and_task_overload(self) -> None:
        bloat = " ".join(["detail"] * 650)
        self.assertIn("prompt-bloat", rules_of(bloat))

        overloaded = (
            "Research the market and also write a memo and also build a website "
            "and also summarize the PDF and also translate it into Spanish."
        )
        self.assertIn("task-overload", rules_of(overloaded))

    def test_research_source_guidance(self) -> None:
        weak = "Research whether cold plunges help muscle recovery and compare tradeoffs carefully."
        self.assertIn("missing-source-guidance", rules_of(weak))

        strong = (
            "Research whether cold plunges help muscle recovery and compare tradeoffs carefully. "
            "Use peer-reviewed studies and official sports medicine docs, cite exact URLs, and do not guess."
        )
        self.assertNotIn("missing-source-guidance", rules_of(strong))

    def test_json_checks(self) -> None:
        weak = "Extract name and role from the text into JSON."
        found = rules_of(weak)
        self.assertIn("loose-structured-output", found)
        self.assertIn("missing-schema-example", found)

        strong = (
            "Output valid JSON only with no prose or fences using this exact shape: "
            '{"name": "string", "role": "string"}. Do not invent missing values.\n'
            "---\nInput: Sam is a backend engineer.\n---"
        )
        found_strong = rules_of(strong)
        self.assertNotIn("loose-structured-output", found_strong)
        self.assertNotIn("missing-schema-example", found_strong)

    def test_obsolete_cot_and_timid_target(self) -> None:
        prompt = "Think step by step and make this faster with clear output format and no filler."
        found = rules_of(prompt)
        self.assertIn("obsolete-cot-cue", found)
        self.assertIn("timid-target", found)

    def test_cli_modes_and_exit_codes(self) -> None:
        weak = "Don't you think this great idea is better?"
        r_json = subprocess.run(
            [sys.executable, str(SCRIPT), "--json", "--mode", "critique"],
            input=weak,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(r_json.returncode, 0)
        payload = json.loads(r_json.stdout)
        self.assertEqual(payload["mode"], "critique")
        self.assertTrue(any(f["rule"] == "leading-framing" for f in payload["findings"]))

        r_strict = subprocess.run(
            [sys.executable, str(SCRIPT), "--strict"],
            input=weak,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(r_strict.returncode, 1)

        r_missing = subprocess.run(
            [sys.executable, str(SCRIPT), str(ROOT / "does-not-exist.txt")],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(r_missing.returncode, 2)


if __name__ == "__main__":
    unittest.main()
