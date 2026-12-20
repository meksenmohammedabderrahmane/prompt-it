---
name: prompt-it
description: "Writes, rewrites, audits, and structures high-leverage prompts for LLMs, coding agents, research workflows, writing, and multimodal tasks. Use when the user asks to write or improve a prompt, design a rubric, set up agent context files, eliminate AI slop, run ambitious optimization passes, or build a prompt template."
metadata:
  version: "1.0.0"
  author: "meksenmohammedabderrahmane"
  repository: "https://github.com/meksenmohammedabderrahmane/prompt-it"
  category: "prompt-engineering"
  tags:
    - prompting
    - prompt-engineering
    - agents
    - context-engineering
    - rubrics
---

# Prompt It

Practical protocol for writing, auditing, and upgrading prompts across coding agents, reasoning models, research, writing, and multimodal tools.

## Core Principles

1. **Frame the outcome, not the click-by-click steps.** Give modern models the goal, relevant context, constraints, and a way to verify their work. Let them pick tool sequences and intermediate reasoning steps.
2. **Curate context like onboarding a sharp new hire.** Include the facts, files, examples, and background they cannot know on their own. Start a fresh thread when switching to an unrelated topic so old context does not bleed in.
3. **Give a verification loop.** Whenever possible, pair the task with tests, screenshots, CLI commands, rubrics, or executable code so the model can inspect its own result and iterate.
4. **Match effort to the problem.** Use plans and outlines before full drafts or big edits. Changing two lines of an outline or plan saves rewriting whole sections later.
5. **Kill sycophancy.** Frame questions neutrally without hinting at the answer you hope to hear. For critiques, require an objective yes/no rubric where each item is scored before summing the total.
6. **Ban filler and slop explicitly.** Tell the model what not to do (length caps, banned phrases, format limits, no em dashes, no preamble). Negative constraints steer output sharply.

## Task Routing

Pick the matching playbook before drafting or rewriting a prompt:

| Task | Load Reference | Key Move |
| --- | --- | --- |
| Coding agent task, repo onboarding, MCP/CLI setup, parallel runs | [references/agentic-coding.md](references/agentic-coding.md) | Q&A first, plan before edits, attach verification loop |
| Writing short `CLAUDE.md` / `AGENTS.md` / `SKILL.md` files or trimming bloated prompts | [references/context-files.md](references/context-files.md) | Under 100 lines, non-obvious rules only, prune old advice |
| Performance speedup, major refactor, breaking past mediocre output | [references/ambitious-prompting.md](references/ambitious-prompting.md) | Set high ceilings, anchor possibility, use speed/altitude/depth/range |
| General prompt rewrite, structured JSON, classification, interview mode | [references/core-techniques.md](references/core-techniques.md) | Role, audience, tone, format, few-shot, negative constraints |
| Research, brainstorming, writing, editing, critique, avoiding sycophancy | [references/research-and-thought-partner.md](references/research-and-thought-partner.md) | Grounding tier, neutral framing, objective rubric, progressive outlining |
| Images, vision inputs, simple apps/games, spreadsheet/data analysis | [references/multimodal-and-apps.md](references/multimodal-and-apps.md) | Refine image prompts in text first, Goal-Input-Output, code execution |
| Copy-paste starting points | [references/templates.md](references/templates.md) | Adaptable prompts for common workflows |
| Real worked rewrites | [examples/before-and-after.md](examples/before-and-after.md) | Side-by-side raw vs. upgraded prompts |
| A/B testing prompt quality | [evals/README.md](evals/README.md) | 6 benchmark scenarios with binary yes/no rubrics |

## Named Output Modes

When the user asks for one of these modes, return the exact shape below instead of meandering prose:

| Mode | Output Shape |
| --- | --- |
| `audit` | Findings list (severity, what is weak, exact fix) using `scripts/audit_prompt.py` when available. |
| `rewrite` | Ready-to-paste upgraded prompt inside one code block + 3 short bullets explaining what changed. |
| `interview` | Ask one focused question at a time until key context is clear, then output the final prompt. |
| `rubric` | Weighted categories with binary YES/NO criteria; instruct the grader to sum totals only at the end. |
| `ambitious` | High-ceiling target, possibility anchor, rawest inputs, outside verification check (no scope bloat). |
| `context-file` | Concise `AGENTS.md` / `CLAUDE.md` under 100 lines with commands, key paths, non-obvious rules, and verification gate. |

## Default Workflow

When asked to write or improve a prompt:

1. **Identify the job and model tier.** Clarify whether this is a chat answer, reasoning/analysis task, agentic repo edit, research synthesis, writing draft, or multimodal/app build.
2. **Audit the draft (if one exists).** Check for:
   - Missing context a smart newcomer would need
   - Vague commands without role, audience, format, or length
   - Missing negative constraints ("do not...")
   - Leading wording that invites agreement
   - Too many unrelated jobs stuffed into one prompt
   - Missing verification step (tests, rubric, schema, code execution)
   For quick mechanical checks on a file or pasted draft, run:
   ```bash
   python scripts/audit_prompt.py path/to/prompt.txt
   python scripts/audit_prompt.py path/to/prompt.txt --mode coding
   ```
3. **Ask or interview only if high-leverage context is missing.** If the user does not know what details matter, use interview mode: ask one focused question at a time until key constraints are clear, then produce the final prompt.
4. **Build the prompt with clean structure.** Use clear sections or delimiters (`---`, XML tags, or Markdown headings) to separate instructions, constraints, examples, and input data.
5. **Add an anti-slop / verification tail.**
   - For code/agents: require a plan first (for large changes) and a concrete check (tests, build, screenshot, diff).
   - For writing: outline first, iterate, then draft. Ban filler phrasing and formatting ticks the user dislikes.
   - For critique/review: use neutral wording and a yes/no rubric, summing scores only at the end.
   - For structured output: show an exact example shape and specify output-only (no extra prose).
6. **Return the final prompt ready to paste**, plus a brief note on what changed and why (optional follow-ups only when useful).

## Fast Upgrade Checklist

| Weak Prompt Pattern | Strong Upgrade |
| --- | --- |
| "Make this faster." | "Make this 100x faster, or find the biggest structural bottleneck. A strong engineer already hit 10x here. Benchmark before and after." |
| "Write a blog post about X." | Give raw notes, ask for 3 outline options first, iterate on the chosen outline, expand to bullets, then draft. |
| "Don't you think my idea is good? Critique it." | "Evaluate this idea neutrally using the yes/no rubric below. Score each item first, then sum the total." |
| "Implement this huge feature." | "Explore the repo first. Make a plan with files to change, risks, and test checks. Wait for approval before editing." |
| "Think step by step." (on modern reasoning models) | Attach full context and say "read everything and think hard before answering" (or enable thinking/reasoning mode). |
| "Summarize this." | Define role, audience, exact bullet count, what to prioritize, and what to exclude. |
| "Review your own output." (same thread) | Open a fresh thread, present the draft neutrally without saying AI wrote it, and grade against a rubric. |

## Writing Rules for Prompts and Outputs

- Keep instructions direct and concrete.
- Prefer plain punctuation (commas, colons, periods, parentheses) over em dashes.
- Never assume the model remembers details outside the current context window.
- When voice-dictated input is messy or has typos, extract intent directly; modern models handle rough grammar well, so keep structure crisp without lecturing about typos.
