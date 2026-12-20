# Writing Short Agent Context Files and Compressing Prompts

Long instruction files do not make agents smarter. They eat context budget, bury critical rules, and make the model skim over what matters.

## What Belongs in `CLAUDE.md` / `AGENTS.md`

Target under 100 lines at the repo root. Include only what an agent cannot easily guess by reading one or two files:

- **Exact commands:** build, test, lint, typecheck, and dev server commands.
- **Non-obvious architecture rules:** boundaries that break things if crossed (for example, "never import DB client inside `src/ui/`").
- **Repo conventions:** commit format, error handling pattern, where shared helpers live.
- **Verification rule:** what must pass before finishing a task.
- **Pointers, not dumps:** link to deeper docs (`docs/auth.md`) or folder-level nested rules instead of pasting manuals inline.

What to leave out:
- Generic coding advice ("write clean code", "follow best practices").
- Full directory trees that go stale after two PRs.
- Rules the linter/formatter already enforces automatically.
- Workarounds for bugs an older model had (prune rules whenever models upgrade).

## Starter Skeleton

```markdown
# Project Rules

## Commands
- Test: `npm test`
- Typecheck: `npm run typecheck`
- Lint: `npm run lint`

## Key Paths
- API routes: `src/api/`
- Shared validation: `src/lib/schemas.ts`
- Redis helper: `src/lib/redis.ts`

## Non-Obvious Rules
- Always validate request bodies with Zod schemas from `src/lib/schemas.ts`.
- Never hit Postgres directly from route handlers; use services in `src/services/`.
- Keep external API fixtures in `tests/fixtures/`; do not call live APIs in unit tests.

## Before Finishing
- Run `npm test` and `npm run typecheck` on touched areas.
- Report exact command results and note anything skipped.
```

## Self-Updating Loop

When an agent repeats a real mistake in a repo:
1. Fix the task.
2. Add one short, concrete rule to `CLAUDE.md` / `AGENTS.md` (or the relevant nested directory file) explaining what to do instead.
3. Periodically prune outdated rules.

## Compressing a Bloated Prompt

When a prompt exceeds ~400 to 600 words without clear sections, trim before adding more instructions:

1. **Delete cheerleading and meta-talk:** "Please be very thorough and do your absolute best job."
2. **Merge duplicate rules:** If the same constraint appears in three paragraphs, keep it once under `Constraints:`.
3. **Move static reference material out:** Link files or put rare edge cases in `references/` instead of pasting them every turn.
4. **Replace prose explanations with one crisp example:** One 3-line input/output example often replaces 150 words of description.
5. **Split stacked jobs:** If the prompt asks to research, outline, draft, translate, and build a UI in one shot, turn it into 2 or 3 sequential turns.
