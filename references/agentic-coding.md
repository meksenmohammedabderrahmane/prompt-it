# Agentic Coding Workflows

Playbook for working with terminal and IDE coding agents (Claude Code, Codex, Cursor, Antigravity, etc.).

## 1. Start with Codebase Q&A

Before asking an agent to edit code in a new repo, start with questions. This builds fast intuition for the codebase and teaches you where the agent succeeds in one shot versus where it needs tighter guidance.

Good starter questions:
- "How is `X` used across this repo? Show real call sites and how it gets instantiated."
- "Look through git history: why does `foo()` take 15 arguments, and which commits or issues introduced them?"
- "Summarize everything I shipped this week from git log."
- "Fetch issue `#123` and explain how it connects to the current code path."

Do not micromanage which search commands to run. Tell the agent to check git history, files, or issues and let it pick the commands.

## 2. Plan Before Editing

For anything beyond a small fix, stop the agent from jumping straight into code.

```text
Explore the relevant files first. Do not edit code yet.
Propose a plan covering:
- Files to change
- Key tradeoffs or risks
- How we will verify the change
Wait for my approval before writing code.
```

You do not always need a special mode. Explicitly asking for a plan and approval before edits prevents large, off-target diffs.

## 3. Close the Feedback Loop

Agents improve dramatically when they can inspect their own work and iterate. Give them a tool that turns quality into observable output:

| Domain | Verification Loop |
| --- | --- |
| Backend / logic | Unit tests, integration tests, typecheck, linter |
| Web UI | Headless browser / Puppeteer screenshot compared to mock |
| Mobile UI | Simulator screenshot and layout check |
| Data / perf | Benchmark script comparing before and after |
| CLI tools | Sample invocation with expected stdout/stderr |

Attach design mocks or screenshots directly when asking for UI work, and let the agent run 2 to 3 visual check-and-fix passes.

## 4. Connect Team Tools (CLI and MCP)

Instead of explaining internal workflows manually every session:
- **CLI tools:** Tell the agent the command exists and ask it to inspect `--help` to learn flags. Save recurring tool notes in the project context file.
- **MCP servers:** Check a shared config file (for example `.mcp.json`) into the repo so the whole team gets the same tools (such as browser testing or issue trackers) automatically.

## 5. Persistent Context Hierarchy

Keep persistent context short and focused. Bloated instruction files waste context and dilute signal.

Layer context by scope:
1. **Enterprise / org policy:** Shared rules, auto-approved safe commands, and blocked commands/URLs.
2. **User global config:** Personal preferences across all repos.
3. **Project root (`CLAUDE.md` / `AGENTS.md`):** Checked into git for the team. Include common build/test commands, style rules, key files, and core architecture decisions.
4. **Local override (untracked):** Personal project notes you do not commit.
5. **Nested child directory docs:** Short folder-specific rules loaded only when the agent works inside that directory.

Also save repeatable multi-step prompts as project slash commands or skills so you write them once and share them across the team.

## 6. High-Bandwidth Habits and Safety

- **Speak detailed prompts:** Voice dictation produces richer context faster than hand typing.
- **Pass images directly:** Paste, drag, or link file paths for mocks, error screenshots, or whiteboards.
- **Interrupt early:** If an agent starts drifting (for example, 19 lines look right and 1 line is wrong), stop it immediately, give the exact correction, and let it continue.
- **Pipe as a Unix utility:** In headless mode (for example `-p` with JSON output), pipe logs, `git status`, or CLI output straight into a prompt for CI, triage, and automation.
- **Run parallel sessions safely:** Use separate repo checkouts or `git worktree` (often with tmux/SSH) so concurrent agents never clobber the same working tree.
- **Scope permissions tightly:** Desktop and coding agents can edit or delete files without a recycle bin or undo history. Point them at the narrowest folder needed, keep git clean for easy rollback, and review permission prompts for destructive commands.
- **Keep short git incantations:** Concise instructions like "commit, push, and open a PR" work well when the repo already has clear history and conventions.
