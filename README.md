# prompt-it

A portable `SKILL.md` agent skill for writing, rewriting, auditing, and testing prompts across coding agents, reasoning models, research workflows, writing, and multimodal tools.

Follows the open `SKILL.md` layout used by Claude Code, Antigravity, Cursor, Codex, OpenCode, and similar tools.

## Layout

```text
prompt-it/
├── .github/workflows/ci.yml                  # Unit, link, frontmatter, and dash-free checks
├── SKILL.md                                  # Core skill entry point, routing, and output modes
├── references/
│   ├── agentic-coding.md                     # Repo Q&A, plans, feedback loops, parallel worktrees
│   ├── context-files.md                      # Short AGENTS.md / CLAUDE.md authoring and prompt trimming
│   ├── ambitious-prompting.md                # High-ceiling targets, possibility anchor, 4 dimensions
│   ├── core-techniques.md                    # Steering, schemas, negative constraints, interview mode
│   ├── research-and-thought-partner.md       # Grounding, anti-sycophancy, rubrics, progressive outlining
│   ├── multimodal-and-apps.md                # Vision limits, image prompts, simple apps, data analysis
│   └── templates.md                          # 12 copy-paste prompt templates
├── examples/
│   └── before-and-after.md                   # 5 worked raw vs. upgraded prompt rewrites
├── evals/
│   ├── README.md                             # Anonymous A/B evaluation workflow
│   └── scenarios.json                        # 6 benchmark scenarios with binary YES/NO rubrics
├── scripts/
│   └── audit_prompt.py                       # Task-aware stdlib prompt linter
├── tests/
│   ├── test_audit_prompt.py                  # Linter unit tests and regression checks
│   └── test_repo_hygiene.py                  # Frontmatter, links, eval schema, zero-dash checks
├── LICENSE
└── README.md
```

## Install

Clone directly into your tool's skills folder:

```bash
# Generic open skill directory (Antigravity / OpenCode / multi-tool)
git clone https://github.com/meksenmohammedabderrahmane/prompt-it ~/.agents/skills/prompt-it

# Claude Code
git clone https://github.com/meksenmohammedabderrahmane/prompt-it ~/.claude/skills/prompt-it

# Codex
git clone https://github.com/meksenmohammedabderrahmane/prompt-it ~/.codex/skills/prompt-it

# Cursor (project-local)
git clone https://github.com/meksenmohammedabderrahmane/prompt-it .cursor/skills/prompt-it
```

Or copy the repository into a project-local `.agents/skills/prompt-it` or `.claude/skills/prompt-it` directory to share it with your team.

## What It Covers

- **Named output modes:** `audit`, `rewrite`, `interview`, `rubric`, `ambitious`, and `context-file` in [SKILL.md](SKILL.md).
- **Agentic coding:** Codebase Q&A first, plan before edits, feedback loops (tests, benchmarks, screenshots), concise `CLAUDE.md` / `AGENTS.md` files, and `git worktree` parallelism.
- **Ambitious prompting:** High-ceiling targets, possibility anchoring, and Felix Rieseberg's 4 dimensions (speed, altitude, depth, range) plus his 4-part Depth meta-prompt.
- **Core prompting:** Role/audience/tone/format steering, delimiters, negative constraints, few-shot examples, strict JSON schemas, interview mode, and fresh-context evaluation.
- **Research and thought partnership:** Context hygiene, grounding modes (pre-trained, web search, deep research), neutral framing against sycophancy, binary YES/NO rubrics summed at the end, and progressive outlining to avoid AI slop.
- **Multimodal and simple apps:** Text-first image prompt crafting, vision limits, Goal / Inputs / Outputs mini-app specs, and code-execution data analysis.
- **Worked examples and evals:** 5 before/after rewrites in [examples/before-and-after.md](examples/before-and-after.md) and 6 A/B eval scenarios in [evals/README.md](evals/README.md).

## Prompt Audit Script

Zero dependencies (Python 3.10+ stdlib). Auto-detects prompt mode (`general`, `coding`, `writing`, `research`, `critique`, `json`, `ambitious`) or accepts `--mode`:

```bash
python scripts/audit_prompt.py path/to/prompt.txt
python scripts/audit_prompt.py path/to/prompt.txt --mode coding
echo "Don't you think this great idea is better?" | python scripts/audit_prompt.py
python scripts/audit_prompt.py path/to/prompt.txt --json
python scripts/audit_prompt.py path/to/prompt.txt --strict
```

Checks for short or bloated drafts, task overload, missing referenced payloads, missing format/constraints/delimiters, leading wording, score-before-rubric phrasing, missing rubrics, loose JSON requests, obsolete "think step by step" cues, coding prompts without plan gates or verification loops, research without source quality guidance, writing that skips outlining, timid optimization asks, ambitious targets without verification, em/en dashes, AI-slop words, and "not X, it is Y" phrasing.

## Tests

```bash
python -m unittest discover -s tests -v
```

Runs both linter unit tests and repository hygiene checks (YAML frontmatter, broken internal Markdown links, eval schema sums, and zero em/en dashes).

## Sources

Distilled from four talks/courses plus one referenced essay:

1. **Boris Cherny (Anthropic):** *Mastering Claude Code in 30 Minutes*
2. **Chase AI:** Ambitious prompting walkthrough (citing Tobi Lutke, Lauren Tan, and Felix Rieseberg)
3. **Felix Rieseberg (Anthropic):** [How to be more ambitious: A tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)
4. **Tech With Tim:** Prompt engineering full course (steering, few-shot, schemas, interview mode, self-eval, voice dictation)
5. **Andrew Ng (DeepLearning.AI):** *AI Prompting for Everyone* (context, grounding, sycophancy, rubrics, progressive outlining, multimodal, code-backed data analysis)

## License

MIT. See [LICENSE](LICENSE).
