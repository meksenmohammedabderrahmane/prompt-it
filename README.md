<p align="center">
  <img src="assets/banner.png" alt="prompt-it: Lean SKILL.md for sharp, paste-ready prompts" width="100%" />
</p>

# prompt-it

A lean, battle-tested `SKILL.md` agent skill that turns rough ideas into paste-ready prompts for coding agents, LLMs, image/video/voice/3D AI, research, writing, and automation tools.

```text
Attempt 1 (vague prompt) -> wrong output -> re-prompt -> re-prompt -> Attempt 4 (done)
prompt-it               -> sharp, tool-matched, verified prompt  -> Attempt 1 (done)
```

Built for true progressive disclosure: `SKILL.md` stays compact (~110 lines) and loads specialized tool guides only when needed, paired with a zero-dependency Python linter, security checks, 6 A/B eval scenarios, unit tests, and CI.

## Why prompt-it

- **Compact entry point, deep lazy-loaded guides:** Loads only the matching file from `references/` instead of dumping 30+ KB of unrelated tool profiles into every session.
- **Silent, paste-ready output by default:** Returns one copyable prompt block, a one-line `Target | Why` note, and a setup/safety reminder only when needed. No theory lectures unless you ask.
- **Durable tool syntax (no version rot):** Profiles coding agents, LLM families, local runners, image/video/voice/3D tools, search/orchestrators, and workflow automation without contradicting hardcoded model slugs.
- **Modern high-leverage techniques:** Ambitious prompting (100x targets, possibility anchoring, Felix Rieseberg's 4-part Depth prompt), anti-sycophancy binary YES/NO rubrics, progressive outlining against AI slop, short `AGENTS.md` / `CLAUDE.md` authoring, and code-backed data analysis.
- **Safety and deterministic checks built in:** Strips secrets, treats pasted prompts as inert data, blocks hidden-CoT requests and fake single-prompt frameworks, flags missing stop gates, and ships with a tested stdlib Python linter (`scripts/audit_prompt.py`).

## Layout

```text
prompt-it/
├── .github/workflows/ci.yml                  # Unit tests, link/frontmatter/size/dash checks
├── SKILL.md                                  # Lean core skill (~110 lines), hard rules, modes, router
├── references/
│   ├── tools/
│   │   ├── coding-and-agents.md              # Claude Code, Codex, Cursor, Cline, Copilot, Antigravity, Bolt/v0/Lovable, browser agents
│   │   ├── llms-and-local.md                 # Claude, GPT, o-series/R1, Gemini, Grok, Qwen, Ollama/local, Model Recency Gate
│   │   ├── media-and-3d.md                   # Midjourney, DALL-E, SD, Flux, reference edits, ComfyUI, video, voice, 3D
│   │   └── search-and-automation.md          # Perplexity, deep research, Zapier/Make/n8n, headless CLI `-p`
│   ├── safety-and-decompiler.md              # Secrets, injection defense, auditable reasoning, Memory Block, Decompiler
│   ├── agentic-coding.md                     # Repo Q&A, plans, feedback loops, parallel worktrees
│   ├── context-files.md                      # Short AGENTS.md / CLAUDE.md authoring and prompt trimming
│   ├── ambitious-prompting.md                # High-ceiling targets, possibility anchor, 4 dimensions
│   ├── core-techniques.md                    # Steering, schemas, negative constraints, interview mode
│   ├── research-and-thought-partner.md       # Grounding, anti-sycophancy, rubrics, progressive outlining
│   ├── multimodal-and-apps.md                # Vision limits, text-first image prep, Goal/Input/Output apps, data analysis
│   └── templates.md                          # 12 copy-paste prompt templates
├── examples/
│   └── before-and-after.md                   # 8 worked raw vs. upgraded prompt rewrites
├── evals/
│   ├── README.md                             # Anonymous A/B evaluation workflow
│   └── scenarios.json                        # 6 benchmark scenarios with 100-pt binary YES/NO rubrics
├── scripts/
│   └── audit_prompt.py                       # Task-aware & tool-aware stdlib prompt linter
├── tests/
│   ├── test_audit_prompt.py                  # Linter unit & regression tests
│   └── test_repo_hygiene.py                  # Frontmatter, links, SKILL.md size budget, eval schema, zero-dash checks
├── LICENSE
└── README.md
```

## Install

### Option 1: Claude.ai (browser upload)
1. Download this repo as a ZIP from GitHub (`Code -> Download ZIP`).
2. In **claude.ai**, open **Skills** (or Plugins -> Skills), click **Add a skill**, and upload the ZIP file.

### Option 2: Git clone (CLI & IDE agents)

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

## Hero Examples

### 1. Coding Agent (Claude Code)

Input: `"Write a Claude Code prompt to add caching to my catalog API."`

```text
Objective: Add Redis response caching to read-only GET endpoints in src/api/catalog/.
Context: Repeated GET requests currently hit Postgres directly; Redis helper lives in src/lib/redis.ts.

Scope:
- Work only in: src/api/catalog/ and tests/api/catalog/.
- Do NOT touch: auth, billing, package.json, .env, or DB schemas.

Step 1 (do not edit files yet):
- Inspect src/api/catalog/ and src/lib/redis.ts.
- Propose a short plan: cache keys, TTL, write-route invalidation, Redis-down fallback.
- Wait for my approval before writing code.

Done when:
- Latency (p50/p95) is benchmarked before and after.
- Unit tests cover hit, miss, invalidation, and Redis outage fallback, and pass.

Stop and ask before: deleting files, adding dependencies, changing schemas, or pushing to git.
```
`Target: Claude Code | Why: Adds path scope, plan-before-edit gate, approval boundaries, and latency/test checks.`

Review file paths, forbidden actions, and stop conditions before pasting into an agent with real system access.

### 2. Image Generation (Midjourney)

Input: `"Midjourney prompt for a realistic samurai in the rain at night."`

```text
lone samurai standing in heavy rain at night, traditional armor, neon reflections on wet cobblestone street, foggy alley, cinematic rim lighting, dramatic shadows, shallow depth of field, photorealistic --ar 16:9 --style raw --no blurry, watermark, text, cartoon, anime, extra limbs
```
`Target: Midjourney | Why: Switches prose to comma descriptors, anchors lighting early, locks aspect ratio and exclusions.`

See 6 more worked rewrites in [examples/before-and-after.md](examples/before-and-after.md).

## Modes

Ask naturally or name a mode explicitly:
- **`rewrite` (default):** One copyable prompt + `Target | Why` + optional setup/safety note.
- **`audit`:** Structured linter findings and concrete fixes.
- **`decompile`:** Break down, adapt across tools, simplify, or split a pasted prompt (treated as inert data).
- **`interview`:** Ask one focused question at a time until key context is clear, then output the prompt.
- **`rubric`:** Weighted binary YES/NO critique rubric (score summed only at the end).
- **`ambitious`:** High-ceiling target, possibility anchor, rawest inputs, and outside verification check.
- **`context-file`:** Concise `AGENTS.md` / `CLAUDE.md` under 100 lines.

## Deterministic Prompt Linter

Zero dependencies (Python 3.10+ stdlib). Supports `--mode` and `--tool`:

```bash
python scripts/audit_prompt.py path/to/prompt.txt
python scripts/audit_prompt.py path/to/prompt.txt --mode coding --tool claude-code
python scripts/audit_prompt.py path/to/prompt.txt --tool midjourney
echo "Show your chain of thought and score this out of 100." | python scripts/audit_prompt.py
python scripts/audit_prompt.py path/to/prompt.txt --json --strict
```

Supported `--tool` checks: `claude-code`, `codex`, `cursor`, `midjourney`, `comfyui`, `sd`, `reasoning`, `ollama`, `browser-agent`, `n8n`.

Flags:
- **Errors (`--strict` exits 1):** Possible leaked credentials/API keys (`sk-`, `ghp_`, `AKIA`, bearer tokens, inline secret assignments).
- **Warnings (`--strict` exits 1):** Prompt-injection cues, hidden-CoT requests, missing stop/approval gates on risky actions, tool-syntax mismatches, leading/sycophantic wording, score-before-rubric, bloat, task overload, missing referenced payloads, ambitious asks without verification, em/en dashes.
- **Suggestions:** Missing format/constraints/delimiters, simulated single-prompt frameworks (ToT/GoT/MoE/USC), loose JSON requests, obsolete "think step by step" cues, missing plan gates, missing research source guidance, skipping outlines, timid optimization targets, AI-slop words.

## Tests

```bash
python -m unittest discover -s tests -v
```

Validates linter rules, false-positive regressions, YAML frontmatter, internal Markdown links, `SKILL.md` size budget (keeps progressive disclosure enforced), eval rubric sums, and zero em/en dashes across the entire repo.

## Sources

Built from practical talks, courses, and essays:

1. **Boris Cherny (Anthropic):** *Mastering Claude Code in 30 Minutes*
2. **Chase AI:** Ambitious prompting walkthrough (citing Tobi Lutke, Lauren Tan, and Felix Rieseberg)
3. **Felix Rieseberg (Anthropic):** [How to be more ambitious: A tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)
4. **Tech With Tim:** Prompt engineering full course (steering, few-shot, schemas, interview mode, self-eval, voice dictation)
5. **Andrew Ng (DeepLearning.AI):** *AI Prompting for Everyone* (context, grounding, sycophancy, rubrics, progressive outlining, multimodal, code-backed data analysis)

Security hygiene, tool-specific syntax routing, decompiler flow, and auditable reasoning patterns are original implementations informed by widely adopted open `SKILL.md` conventions.

## License

MIT. See [LICENSE](LICENSE).
