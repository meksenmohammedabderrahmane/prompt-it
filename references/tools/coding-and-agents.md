# Tool Profiles: Coding, IDE, Full-Stack, and Browser Agents

Load this file only when targeting a coding agent, IDE assistant, app generator, or browser/computer-use agent.

## Claude Code
- Include: starting state, target state, exact file/directory scope, allowed vs. forbidden actions, **stop conditions**, and verification commands.
- Add an explicit approval gate: `"Stop and ask before deleting files, adding dependencies, changing database schemas, or running destructive commands."`
- Prevent over-scoping: `"Only make changes directly requested. Do not add unrequested refactors, features, or abstractions."`
- Use subagents only for genuinely independent, sizeable tracks; request tool-backed evidence (test output, diffs, benchmarks) rather than self-praise.
- For large work, require a short plan and approval before edits.

## Codex CLI / Coding Agent Workspaces
- Structure as: **Goal, Context, Scope, Constraints, Approval Boundaries, Done**.
- Do not infer the underlying model from the product name; apply the matching model-family rule from [llms-and-local.md](llms-and-local.md).
- Include exact test/lint/build commands when known.
- Keep one primary agent responsible for synthesis; if delegating, bound each subagent's deliverable and cap concurrency.
- Request a concise rationale, changed-file summary, and verification output (never hidden reasoning).

## Cursor / Windsurf
- Anchor every edit to a **file path and function/component name**. Never send unanchored global instructions.
- Required fields: `File`, `Current behavior`, `Desired change`, `Do not touch`, `Stack/version`, and `Done when:`.
- Split broad refactors into sequential one-slice prompts instead of one giant diff.

## Cline / Agentic IDE Extensions
- Match prompt style to whichever underlying model the user selected.
- State exact editable vs. untouched files, terminal/package approval rules (`"Ask before installing dependencies or running shell commands"`), and concrete stop conditions.
- Break multi-feature work into reviewable checkpoints.

## GitHub Copilot (Inline / Autocomplete)
- Place the exact function signature, type hints, docstring, or comment right above the cursor.
- Specify inputs, return type, edge cases, and what the function must NOT do. Copilot continues the nearest literal pattern.

## Antigravity / Artifact-First Agent IDEs
- Describe outcomes, not click-by-click steps.
- Request a reviewable artifact (task list or implementation plan) before execution for non-trivial changes.
- Leverage built-in verification (for example browser checks at mobile and desktop viewports like `375px` and `1440px`) when building UI.
- Set autonomy boundaries explicitly (ask before destructive commands) and keep one deliverable per session.

## Devin / SWE-agent / Long-Horizon Autonomous Agents
- Always specify: **starting state**, **target state**, **filesystem boundary** (for example `"Work only inside src/. Do not touch CI, infra, or config files."`), **forbidden actions**, and **retry limits** (stop if an error fails twice).
- Require milestone summaries backed by command output.

## Full-Stack App Generators (Bolt, v0, Lovable, Figma Make, Google Stitch)
- Default failure mode is bloated boilerplate. Explicitly list: stack/version, what to build, and **what NOT to scaffold** (`"Do not add auth, dark mode, analytics, or extra pages"`).
- **Lovable:** Lean into concrete visual/UX specs (palette hex codes, typography, spacing, section order).
- **v0:** State clearly if you do not want Next.js/Vercel defaults.
- **Bolt:** Separate frontend, backend, and DB responsibilities explicitly.
- **Figma Make:** Reference exact Figma frame/component names.
- **Google Stitch:** Describe the interface goal rather than implementation; mention Material Design 3 if targeting Google-native UI.

## Computer-Use / Browser Agents
- Describe the **outcome and hard constraints**, not click coordinates (for example price cap, airline/stop limits, date window, excluded domains).
- Add strict permission walls: `"Research only. Do not purchase, submit forms, send messages, or change account settings without asking me first."`
- Define clear stop conditions before irreversible actions.
