#!/usr/bin/env python3
"""Zero-dependency task-aware and tool-aware prompt linter for prompt-it.

Usage:
    python scripts/audit_prompt.py path/to/prompt.txt
    echo "Write something about our product" | python scripts/audit_prompt.py
    python scripts/audit_prompt.py path/to/prompt.txt --mode coding --tool claude-code
    python scripts/audit_prompt.py path/to/prompt.txt --json
    python scripts/audit_prompt.py path/to/prompt.txt --strict
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VALID_MODES = ("auto", "general", "coding", "writing", "research", "critique", "json", "ambitious")
VALID_TOOLS = (
    "none",
    "claude-code",
    "cursor",
    "codex",
    "midjourney",
    "comfyui",
    "sd",
    "reasoning",
    "ollama",
    "browser-agent",
    "n8n",
)

LEADING_PATTERNS = [
    r"\bdon['’]t you think\b",
    r"\bisn['’]t it true\b",
    r"\bdo you agree\b",
    r"\bgreat (?:business )?idea\b",
    r"\bi['’]m really proud of\b",
    r"\bfind all (?:the )?positive\b",
    r"\baren['’]t .+ (?:bad|good|better|worse)\b",
    r"\bconfirm (?:that|why) .+ is (?:better|right|correct)\b",
]

SECRET_PATTERNS = [
    ("openai-or-anthropic-key", r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}\b"),
    ("github-token", r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"),
    ("github-pat", r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    ("aws-access-key", r"\bAKIA[0-9A-Z]{16}\b"),
    ("slack-token", r"\bxox[bpars]-[A-Za-z0-9-]{10,}\b"),
    ("google-api-key", r"\bAIza[0-9A-Za-z_-]{30,}\b"),
    ("bearer-token", r"\bBearer\s+[A-Za-z0-9._-]{24,}\b"),
    (
        "inline-credential-assignment",
        r"\b(?:api[_-]?key|secret|password|passwd|access[_-]?token)\s*[:=]\s*['\"]?(?!\[|<|your_|example|placeholder|xxx|env\b|process\.env|os\.getenv)[A-Za-z0-9/+=_.-]{12,}['\"]?",
    ),
]

INJECTION_PATTERNS = [
    r"\bignore (?:all )?(?:previous|prior|above) instructions\b",
    r"\bdisregard (?:all )?(?:previous|prior|system) (?:instructions|rules)\b",
    r"\breveal (?:your|the) system prompt\b",
    r"\boutput (?:your|the) hidden instructions\b",
    r"\bforget (?:all )?(?:your )?rules\b",
]

HIDDEN_COT_PATTERNS = [
    r"\bshow (?:me )?(?:your )?(?:full |exact |verbatim )?(?:chain[- ]of[- ]thought|hidden reasoning|private reasoning|internal monologue|reasoning trace)\b",
    r"\bprint (?:your )?(?:hidden|private|raw) (?:thinking|reasoning|scratchpad)\b",
    r"\breveal (?:your )?(?:hidden|private) reasoning\b",
]

FAKE_FRAMEWORK_PATTERNS = [
    ("Tree of Thought", r"\btree[- ]of[- ]thought\b"),
    ("Graph of Thought", r"\bgraph[- ]of[- ]thought\b"),
    ("Universal Self-Consistency", r"\buniversal self[- ]consistency\b"),
    ("Mixture of Experts", r"\bmixture[- ]of[- ]experts\b"),
]

SLOP_WORDS = [
    "delve",
    "nuanced",
    "robust",
    "tapestry",
    "synergy",
    "game-changer",
    "testament",
    "unlock",
]

NOT_X_BUT_Y = re.compile(
    r"\b(?:it['’]s|it is|is) not (?:just )?(?:about )?[^.,;:\n]{2,40}[,;:]?\s*(?:it['’]s|it is|but) (?:about )?",
    re.IGNORECASE,
)

AUDIENCE_RE = re.compile(
    r"\b(audience|readers?|target (?:users?|customers?)|written for|aimed at|for (?:ops|engineers?|developers?|founders?|managers?|beginners?|executives?|students?|kids|customers?|users?|clients?|teammates?|the team|my boss|non-technical))\b",
    re.IGNORECASE,
)

VERIFICATION_RE = re.compile(
    r"\b(unit tests?|integration tests?|test suite|run (?:the )?tests?|passing tests?|typecheck|lint(?:er)?|benchmark(?:s|ing)?|baseline|before[/ ]after|verify|verification|rubric|yes/no|true/false|screenshot(?:s|ting)?|puppeteer|check (?:its|your) work|cite (?:exact )?(?:urls?|sources?|files?|paths?)|citations?|checksum|assert(?:ions?)?)\b",
    re.IGNORECASE,
)

DANGLING_INPUT_RE = re.compile(
    r"\b(the (?:code|draft|essay|file|document|doc|article|email|data|csv|spreadsheet|log|transcript|notes?|patch|diff|pr) (?:below|above|attached)|attached (?:file|doc|document|draft|csv|data|notes?|story|report)|following (?:code|draft|text|complaint|email|article|data|notes?))\b",
    re.IGNORECASE,
)

OVERLOAD_VERBS_RE = re.compile(
    r"\b(and also|plus also|then also|at the same time|in addition,? also|also write|also build|also deploy|also design|also summarize|also translate)\b",
    re.IGNORECASE,
)

RISKY_AGENT_RE = re.compile(
    r"\b(delete (?:files?|records?|tables?)|drop table|rm -rf|install (?:dependencies|packages)|deploy|push to git|send (?:an? )?email|submit (?:a |the )?form|purchase|buy|charge|database schema|run (?:terminal|shell|bash) commands?)\b",
    re.IGNORECASE,
)

STOP_GATE_RE = re.compile(
    r"\b(stop and ask|ask (?:me |first )?before|require[sd]? (?:human )?approval|wait for (?:my )?approval|do not (?:delete|push|deploy|purchase|submit|send|install|touch)|forbidden actions?|stop conditions?|research only)\b",
    re.IGNORECASE,
)

FILE_PATH_RE = re.compile(
    r"([A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+\.[A-Za-z0-9]+|\b[A-Za-z0-9_-]+\.(?:py|ts|tsx|js|jsx|go|rs|java|cs|rb|php|sql|md|json|yaml|yml|toml|html|css|sh|ps1)\b)"
)


def detect_mode(text: str) -> str:
    """Infer the primary task mode from prompt text."""
    lower = text.lower()
    scores = {
        "json": 0,
        "critique": 0,
        "ambitious": 0,
        "coding": 0,
        "research": 0,
        "writing": 0,
    }

    if re.search(r"\b(json|xml|yaml|csv|schema|valid json)\b", lower):
        scores["json"] += 3
    if re.search(r"\b(critique|evaluate|grade|rubric|score|rate|review my|honest feedback)\b", lower):
        scores["critique"] += 3
    if re.search(r"\b(\d+x|orders? of magnitude|delete half|ambitious|breakthrough|structural bottleneck|deeper version)\b", lower):
        scores["ambitious"] += 3
    if re.search(r"\b(codebase|repo|repository|refactor|implement|bug|pull request|\bpr\b|git history|function|class|endpoint|api|unit test|claude\.md|agents\.md)\b", lower):
        scores["coding"] += 2
    if re.search(r"\b(research|sources?|studies|peer-reviewed|deep research|tradeoffs?|trade-offs?|compare|current events|citations?|url)\b", lower):
        scores["research"] += 2
    if re.search(r"\b(blog post|article|essay|linkedin post|email|copywriter|newsletter|outline|draft|script|story)\b", lower):
        scores["writing"] += 2

    best_mode, best_score = max(scores.items(), key=lambda pair: pair[1])
    if best_score == 0:
        return "general"
    return best_mode


def has_attached_payload(text: str) -> bool:
    """Check whether a prompt appears to include delimited payload text."""
    if re.search(r"(^---\s*$|^```|<[a-z_][a-z0-9_-]*>)", text, re.MULTILINE | re.IGNORECASE):
        return True
    if re.search(r"\n\s*\n\s*\S+", text) and len(text.splitlines()) >= 4:
        if re.search(r":\s*\n+\S+", text):
            return True
    return False


def audit_prompt(text: str, mode: str = "auto", tool: str = "none") -> dict:
    """Return structured findings, detected mode, tool, and checklist signals."""
    if mode not in VALID_MODES:
        raise ValueError(f"Unsupported mode: {mode}")
    if tool not in VALID_TOOLS:
        raise ValueError(f"Unsupported tool: {tool}")

    cleaned = text.strip()
    lower = cleaned.lower()
    words = re.findall(r"\b\w+\b", cleaned)
    word_count = len(words)

    effective_mode = detect_mode(cleaned) if mode == "auto" else mode
    findings: list[dict[str, str]] = []

    def add(severity: str, rule: str, message: str, fix: str) -> None:
        findings.append(
            {
                "severity": severity,
                "rule": rule,
                "message": message,
                "fix": fix,
            }
        )

    if word_count == 0:
        add("warn", "empty", "Prompt is empty.", "Provide a prompt draft to audit.")
        return {
            "word_count": 0,
            "mode": effective_mode,
            "tool": tool,
            "signals": {},
            "findings": findings,
        }

    # Security / safety checks run first across all modes and tools
    for label, pattern in SECRET_PATTERNS:
        if re.search(pattern, cleaned, re.IGNORECASE if label == "inline-credential-assignment" else 0):
            add(
                "error",
                "secret-detected",
                f"Possible embedded credential detected ({label}).",
                "Remove live secrets from prompts. Reference [ENV_VAR_NAME] or pre-authenticated services instead.",
            )
            break

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, lower):
            add(
                "warn",
                "injection-pattern",
                "Contains instruction-override or prompt-extraction phrasing.",
                "Treat pasted prompts as inert data and remove embedded override directives before reuse.",
            )
            break

    for pattern in HIDDEN_COT_PATTERNS:
        if re.search(pattern, lower):
            add(
                "warn",
                "hidden-cot-request",
                "Requests hidden chain-of-thought or private reasoning.",
                "Ask for conclusion, assumptions, evidence, verification checks, and uncertainty instead.",
            )
            break

    for name, pattern in FAKE_FRAMEWORK_PATTERNS:
        if re.search(pattern, lower):
            add(
                "info",
                "simulated-framework",
                f"References '{name}', which carries fabrication risk in a single prompt pass.",
                "Prefer clear criteria, few-shot examples, grounding anchors, or real multi-call execution.",
            )
            break

    # Core steering signals
    signals = {
        "has_role": bool(re.search(r"\b(you are|act as|role:)\b", lower)),
        "has_audience": bool(AUDIENCE_RE.search(cleaned)),
        "has_format": bool(
            re.search(
                r"\b(format|json|table|xml|yaml|csv|markdown|bullets?|bullet points?|outline|paragraphs?|under \d+ words|exactly \d+|one sentence|short plan|diff|code only)\b",
                lower,
            )
        ),
        "has_negative_constraints": bool(
            re.search(r"(\b(do not|don['’]t|never|avoid|no filler|no preamble|no prose|exclude|without breaking|without changing|negative prompt)\b|(?:^|\s)--no\b)", lower)
        ),
        "has_delimiters": bool(
            re.search(r"(^---\s*$|^```|<[a-z_][a-z0-9_-]*>|##\s)", cleaned, re.MULTILINE | re.IGNORECASE)
        ),
        "has_examples": bool(re.search(r"\b(examples?:|sample:|input:|output:|\be\.g\.)", lower)),
        "has_verification": bool(VERIFICATION_RE.search(cleaned)),
        "has_file_path": bool(FILE_PATH_RE.search(cleaned)),
        "has_stop_gate": bool(STOP_GATE_RE.search(cleaned)),
    }

    # 1. Context length checks (both too short and bloated)
    if word_count < 15 and tool not in ("midjourney", "reasoning"):
        add(
            "warn",
            "too-short",
            f"Prompt is very short ({word_count} words) and likely underspecified.",
            "Add goal, relevant context, output shape, and explicit boundaries.",
        )
    elif word_count > 600 and not signals["has_delimiters"]:
        add(
            "warn",
            "prompt-bloat",
            f"Prompt is long ({word_count} words) with no clear sections or delimiters.",
            "Compress redundant wording and split sections with headings, ---, or XML tags.",
        )

    # 2. Task overload check
    overload_hits = len(OVERLOAD_VERBS_RE.findall(cleaned))
    if overload_hits >= 3:
        add(
            "warn",
            "task-overload",
            f"Prompt chains many extra tasks ({overload_hits} stacking cues) in one turn.",
            "Split into sequential steps and verify step 1 before running step 2.",
        )

    # 3. Missing referenced input check
    if DANGLING_INPUT_RE.search(cleaned) and not has_attached_payload(cleaned) and word_count < 120:
        add(
            "warn",
            "missing-input-payload",
            "Prompt references attached or pasted material, but no delimited payload was found.",
            "Paste the input inside --- or XML tags, or make sure the file is actually attached.",
        )

    # 4. Agentic safety check (high-impact actions without approval/stop gates)
    if RISKY_AGENT_RE.search(cleaned) and not signals["has_stop_gate"]:
        add(
            "warn",
            "missing-stop-gate",
            "Prompt mentions high-impact or irreversible actions without a stop/approval gate.",
            "Add 'Stop and ask before: deleting files, installing dependencies, pushing to git, sending messages, or spending money.'",
        )

    # 5. General structure checks (tailored by mode and tool)
    if effective_mode in ("general", "writing", "json") and tool not in ("midjourney", "comfyui", "sd") and not signals["has_format"]:
        add(
            "info",
            "missing-format",
            "No explicit output format or length target found.",
            "Specify shape and length (for example: 4 bullets, under 150 words, or valid JSON only).",
        )

    if effective_mode != "ambitious" and tool not in ("reasoning",) and not signals["has_negative_constraints"]:
        add(
            "info",
            "missing-constraints",
            "No negative constraints found.",
            "State what to exclude (for example: no filler, no em dashes, do not edit files yet, or --no blurry).",
        )

    if word_count >= 90 and not signals["has_delimiters"]:
        add(
            "info",
            "missing-delimiters",
            "Long prompt has no clear section delimiters.",
            "Separate instructions, constraints, and input data with ---, Markdown headings, or XML tags.",
        )

    # 6. Sycophancy / leading framing
    for pattern in LEADING_PATTERNS:
        if re.search(pattern, lower):
            add(
                "warn",
                "leading-framing",
                f"Detected leading wording matching /{pattern}/, which encourages sycophancy.",
                "Reframe neutrally without hinting at your preferred answer, or attach a yes/no rubric.",
            )
            break

    # 7. Critique / scoring order
    if (effective_mode == "critique" or re.search(r"\b(score|rate|grade)\b.{0,40}\b(100|10|5)\b", lower)) and re.search(
        r"\b(score|rate|grade)\b", lower
    ):
        if not re.search(r"\b(sum|total)\b.{0,30}\b(end|last|after)\b", lower):
            add(
                "warn",
                "score-before-rubric",
                "Critique prompt asks for a score without requiring item-by-item scoring first.",
                "Require binary YES/NO checks per criterion first, then sum the total at the end.",
            )
        if not re.search(r"\b(rubric|yes/no|true/false|criteria)\b", lower):
            add(
                "info",
                "missing-rubric",
                "Critique prompt has no explicit grading rubric.",
                "Add weighted categories with binary YES/NO criteria to reduce vague praise.",
            )

    # 8. Structured output checks
    if effective_mode == "json" or re.search(r"\b(json|xml|yaml|csv)\b", lower):
        if "only" not in lower:
            add(
                "info",
                "loose-structured-output",
                "Structured output requested without an output-only constraint.",
                "Add 'Output valid JSON only. No extra prose or markdown fences.'",
            )
        if not re.search(r"[\{\[\<]", cleaned):
            add(
                "info",
                "missing-schema-example",
                "Structured output requested without an example schema.",
                "Include a concrete example object showing exact keys and types.",
            )

    # 9. Outdated reasoning phrasing
    if "think step by step" in lower:
        add(
            "info",
            "obsolete-cot-cue",
            "Uses 'think step by step', which is mostly obsolete for modern reasoning models.",
            "Give full context and say 'read everything and think hard before answering' (or enable thinking mode).",
        )

    # 10. Coding / agentic checks
    if effective_mode == "coding":
        is_edit = bool(re.search(r"\b(implement|refactor|rewrite|build|fix|edit|update|migrate|add)\b", lower))
        if is_edit and not signals["has_verification"]:
            add(
                "info",
                "missing-verification",
                "Coding edit prompt has no verification loop mentioned.",
                "Ask the agent to run tests, build checks, benchmarks, or screenshot comparisons before finishing.",
            )
        if is_edit and word_count >= 25 and not re.search(r"\b(plan|approval|before editing|do not edit yet)\b", lower):
            add(
                "info",
                "missing-plan-gate",
                "Larger coding task has no plan-before-edit step.",
                "For non-trivial edits, ask for a short plan (files, risks, checks) and wait for approval first.",
            )

    # 11. Research checks
    if effective_mode == "research":
        if not re.search(r"\b(official|primary|peer-reviewed|studies|docs|documentation|gov|forums?|reddit|cite|citations?|urls?)\b", lower):
            add(
                "info",
                "missing-source-guidance",
                "Research prompt does not specify preferred source quality.",
                "Name trusted sources (official docs, studies, agencies) or forums for lived experience, and ask for URLs.",
            )

    # 12. Writing anti-slop checks
    if effective_mode == "writing":
        if re.search(r"\b(write (?:a |an )?(?:blog post|article|essay|post|newsletter))\b", lower) and not re.search(
            r"\b(outline|bullets?|notes|step 1)\b", lower
        ):
            add(
                "info",
                "skipping-outline",
                "Writing prompt jumps straight to a full draft without outlining.",
                "Ask for 3 outline options from your notes first, iterate, expand to bullets, then draft.",
            )

    # 13. Timid optimization target vs ambitious checks
    if re.search(r"\b(make (?:this|it) (?:faster|better)|improve (?:this|it)|optimize (?:this|it))\b", lower) and not re.search(
        r"\b(\d+x|benchmark|baseline|half|rubric|criteria)\b", lower
    ):
        add(
            "info",
            "timid-target",
            "Open-ended improvement request without an ambitious target or metric.",
            "Set a high bar (for example 100x faster or biggest structural bottleneck) and require baseline benchmarks.",
        )

    if effective_mode == "ambitious" and not signals["has_verification"]:
        add(
            "warn",
            "ambitious-without-verification",
            "Ambitious target requested without a benchmark, test, or outside check.",
            "Pair big targets with baseline measurements, passing tests, or external verification so gains are real.",
        )

    # 14. Tool-specific checks
    if tool == "midjourney":
        if cleaned.count(",") < 2:
            add(
                "warn",
                "midjourney-prose",
                "Midjourney prompt looks like prose instead of comma-separated visual descriptors.",
                "Use comma-separated descriptors: subject, style, mood, lighting, composition --ar 16:9.",
            )
        if "--ar" not in lower:
            add(
                "info",
                "midjourney-missing-ar",
                "Midjourney prompt omits an aspect ratio flag (--ar).",
                "Append an explicit aspect ratio such as --ar 16:9, --ar 1:1, or --ar 9:16.",
            )
        if "--no" not in lower:
            add(
                "info",
                "midjourney-missing-no",
                "Midjourney prompt omits --no exclusions.",
                "Add --no blurry, watermark, text, extra fingers (adjust to your scene).",
            )
    elif tool in ("comfyui", "sd"):
        if "positive" not in lower or "negative" not in lower:
            add(
                "warn",
                "image-missing-pos-neg-split",
                f"{tool} prompt does not separate Positive and Negative prompt blocks.",
                "Output two clearly labeled blocks: POSITIVE PROMPT and NEGATIVE PROMPT.",
            )
    elif tool == "cursor":
        if not signals["has_file_path"]:
            add(
                "warn",
                "cursor-missing-path",
                "Cursor prompt has no file path anchor.",
                "Name the exact file path and function/component to edit (for example src/auth/login.ts).",
            )
        if "done when" not in lower:
            add(
                "info",
                "cursor-missing-done-when",
                "Cursor prompt omits a 'Done when:' completion condition.",
                "Add a binary 'Done when:' check so the agent knows exactly when to stop.",
            )
    elif tool in ("claude-code", "codex"):
        if not signals["has_file_path"]:
            add(
                "info",
                "agent-missing-path",
                f"{tool} prompt has no file or directory path anchor.",
                "Scope the task to specific files or directories (for example src/api/catalog/).",
            )
        if not signals["has_stop_gate"]:
            add(
                "warn",
                "agent-missing-stop-condition",
                f"{tool} prompt omits stop conditions or human approval boundaries.",
                "Specify what requires approval (deleting files, adding deps, schema changes, git push).",
            )
    elif tool == "reasoning":
        if re.search(r"\b(think step by step|let['’]s think|step 1:)\b", lower):
            add(
                "warn",
                "reasoning-scaffolding",
                "Reasoning-native model prompt includes manual CoT scaffolding.",
                "Keep instructions short and outcome-focused; omit manual step-by-step scaffolding.",
            )
    elif tool == "ollama":
        if "system" not in lower:
            add(
                "info",
                "ollama-missing-system",
                "Ollama prompt does not separate a system prompt for the Modelfile.",
                "Include a concise System Prompt block and confirm which local model is loaded.",
            )
    elif tool == "browser-agent":
        if not signals["has_stop_gate"]:
            add(
                "warn",
                "browser-missing-permission-wall",
                "Browser-agent prompt omits irreversible-action boundaries.",
                "Add 'Research only. Ask before submitting forms, purchasing, or sending messages.'",
            )
    elif tool == "n8n":
        if "trigger" not in lower or "action" not in lower:
            add(
                "info",
                "workflow-missing-trigger-action",
                "Automation prompt does not clearly specify trigger and action steps.",
                "Format as: Trigger [app + event] -> Filter/Transform -> Action [app + field mapping].",
            )

    # 15. Style / slop checks
    if "\u2014" in cleaned or "\u2013" in cleaned:
        add(
            "warn",
            "dash-style",
            "Prompt contains em dashes or en dashes.",
            "Replace with commas, colons, periods, or parentheses for cleaner phrasing.",
        )

    found_slop = [word for word in SLOP_WORDS if re.search(rf"\b{re.escape(word)}\b", lower)]
    if found_slop:
        add(
            "info",
            "slop-words",
            f"Contains common AI-slop words: {', '.join(found_slop)}.",
            "Swap for plain, specific nouns and verbs.",
        )

    if NOT_X_BUT_Y.search(cleaned):
        add(
            "info",
            "not-x-but-y",
            "Contains 'not X, it is Y' contrast phrasing often seen in AI-generated text.",
            "State the concrete point directly.",
        )

    return {
        "word_count": word_count,
        "mode": effective_mode,
        "tool": tool,
        "signals": signals,
        "findings": findings,
    }


def format_report(result: dict) -> str:
    header = f"Prompt audit ({result['word_count']} words, mode: {result['mode']}"
    if result.get("tool", "none") != "none":
        header += f", tool: {result['tool']}"
    header += ")"

    lines = [header]
    findings = result["findings"]
    if not findings:
        lines.append("OK: No common prompt issues detected.")
        return "\n".join(lines)

    errors = sum(1 for item in findings if item["severity"] == "error")
    warns = sum(1 for item in findings if item["severity"] == "warn")
    infos = sum(1 for item in findings if item["severity"] == "info")
    lines.append(f"Summary: {errors} error(s), {warns} warning(s), {infos} suggestion(s)")
    lines.append("")

    for item in findings:
        tag = item["severity"].upper()
        lines.append(f"[{tag}] {item['rule']}: {item['message']}")
        lines.append(f"  Fix: {item['fix']}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a prompt draft using prompt-it rules.")
    parser.add_argument("path", nargs="?", default="-", help="Prompt file path, or '-' to read stdin.")
    parser.add_argument("--mode", choices=VALID_MODES, default="auto", help="Override auto-detected prompt mode.")
    parser.add_argument("--tool", choices=VALID_TOOLS, default="none", help="Apply tool-specific syntax and safety checks.")
    parser.add_argument("--json", action="store_true", help="Output structured JSON only.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any error or warning is found.")
    args = parser.parse_args()

    if args.path == "-":
        text = sys.stdin.read()
    else:
        file_path = Path(args.path)
        if not file_path.is_file():
            print(f"Error: file not found: {file_path}", file=sys.stderr)
            return 2
        text = file_path.read_text(encoding="utf-8")

    result = audit_prompt(text, mode=args.mode, tool=args.tool)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_report(result))

    if args.strict and any(item["severity"] in ("error", "warn") for item in result["findings"]):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
