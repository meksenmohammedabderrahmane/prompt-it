# prompt-it

A portable `SKILL.md` agent skill for writing, rewriting, and auditing prompts across coding agents, reasoning models, research workflows, writing, and multimodal tools.

Follows the open `SKILL.md` layout used by Claude Code, Antigravity, Cursor, OpenCode, and similar tools.

## Layout

```text
prompt-it/
├── SKILL.md                                  # Core skill entry point and routing table
├── references/
│   ├── agentic-coding.md                     # Repo Q&A, plans, feedback loops, context hierarchy
│   ├── ambitious-prompting.md                # High-ceiling targets, possibility anchoring, 4 dimensions
│   ├── core-techniques.md                    # Steering, schemas, negative constraints, interview mode
│   ├── research-and-thought-partner.md       # Grounding, anti-sycophancy, rubrics, progressive outlining
│   ├── multimodal-and-apps.md                # Vision limits, image prompts, simple apps, data analysis
│   └── templates.md                          # Copy-paste prompt templates
├── scripts/
│   └── audit_prompt.py                       # Zero-dependency prompt linter (text or --json)
├── LICENSE
└── README.md
```

## Install

Clone straight into your agent's skills directory:

```bash
# Generic open skill directory
git clone https://github.com/meksenmohammedabderrahmane/prompt-it ~/.agents/skills/prompt-it

# Claude Code
git clone https://github.com/meksenmohammedabderrahmane/prompt-it ~/.claude/skills/prompt-it
```

Or drop the folder into a repo's local skills directory (for example `.claude/skills/prompt-it` or `.agents/skills/prompt-it`).

## What It Covers

- **Agentic coding:** Start with codebase Q&A, plan before edits, close the feedback loop with tests/benchmarks/screenshots, manage concise persistent context (`CLAUDE.md` / `AGENTS.md`), and isolate parallel work with `git worktree`.
- **Ambitious prompting:** Replace timid asks ("make this faster") with structural targets, possibility anchoring, and the four dimensions of ambition (speed, altitude, depth, range).
- **Core prompting:** Steer with role, audience, tone, and format; add explicit negative constraints; use few-shot examples and strict JSON schemas; run interview mode when context is missing; grade drafts in fresh threads.
- **Research and thought partnership:** Separate unrelated topics, match grounding mode (pre-trained, web search, deep research), remove leading wording to prevent sycophancy, score with binary yes/no rubrics before summing, and draft with progressive outlining to avoid AI slop.
- **Multimodal and simple apps:** Refine image prompts in text first, spec mini-apps as Goal / Inputs / Outputs, and run code execution for real data analysis.

## Prompt Audit Script

Run the included Python helper (stdlib only, no dependencies) against any prompt file or stdin:

```bash
python scripts/audit_prompt.py path/to/prompt.txt
echo "Don't you think this great idea is better?" | python scripts/audit_prompt.py
python scripts/audit_prompt.py path/to/prompt.txt --json
python scripts/audit_prompt.py path/to/prompt.txt --strict
```

It checks for vague short drafts, missing format or negative constraints, missing delimiters, leading wording, score-before-rubric phrasing, loose JSON requests, obsolete "think step by step" cues, timid optimization asks, missing verification loops, em/en dashes, and common AI-slop words.

## Sources

Distilled from four practical talks and courses on prompting and agentic coding:

1. Boris Cherny (Anthropic): practical Claude Code workflows and context engineering
2. Chase AI: ambitious prompting (featuring ideas from Tobi Lutke, Lauren Tan, and Felix Rieseberg)
3. Tim: prompt engineering fundamentals (steering, few-shot, schemas, interview mode, self-eval)
4. Andrew Ng / DeepLearning.AI: 2026 prompting course (context, grounding, sycophancy, rubrics, progressive outlining, multimodal, code-backed data analysis)

## License

MIT. See [LICENSE](LICENSE).
