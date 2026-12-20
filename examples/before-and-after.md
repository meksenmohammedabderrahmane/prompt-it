# Before and After Examples

Eight concrete prompt rewrites showing what changed and why the new version performs better.

## 1. Repo Feature / Refactor (Coding)

### Before
```text
Implement caching for our API endpoints and make it faster.
```

What breaks:
- Jumps straight into edits with no plan or approval gate.
- Does not say what to measure before and after.
- Leaves out behavior constraints (invalidation, TTL, error paths) and verification.

### After
```text
Task: Add response caching to the read-only catalog endpoints in src/api/catalog/.
Context: Repeated GET requests currently hit Postgres on every call. Redis is already configured in src/lib/redis.ts.

Step 1 (do not edit files yet):
- Explore src/api/catalog/ and src/lib/redis.ts.
- Propose a short plan covering cache keys, TTL, invalidation on write routes, failure fallback if Redis is down, and files to change.
- Wait for my approval before writing code.

Verification after approval:
- Benchmark p50 and p95 latency on the catalog list endpoint before and after.
- Add unit tests for cache hit, cache miss, invalidation, and Redis downtime fallback.
- Run the full test suite and report exact numbers.
```

Why it works: Scopes the change, forces a plan gate before edits, reuses existing infrastructure, and attaches objective latency + test checks.

---

## 2. Ambitious Performance Pass

### Before
```text
This video render script is kind of slow. Can you optimize it?
```

What breaks:
- Invites marginal tweaks (saving 2 seconds on a 30-minute run fulfills the prompt).
- No baseline, no possibility anchor, and no correctness check.

### After
```text
Target: Make our video assembly pipeline 100x faster (or find the biggest structural speedup available).
A strong engineer looked at a similar pipeline and found a 10x runtime speedup, though I do not know where it is here.

Rules:
- Profile and measure baseline timings per stage before changing anything.
- Skip micro-optimizations; inspect repeated clip prep, unnecessary re-encoding, caching, and parallel work.
- Preserve identical output resolution, audio sync, and visual layout.
- Run our layout/regression checks after each change and report before/after timings. Revert anything that does not win clearly.
```

Why it works: Rules out edge-level polish, anchors deeper exploration, forces profiling first, and protects correctness with regression checks.

---

## 3. Neutral Critique With Objective Rubric

### Before
```text
I'm really proud of my new SaaS idea: a browser extension that summarizes YouTube lectures into flashcards. Don't you think it's great? Rate it out of 100 and critique it.
```

What breaks:
- "I'm really proud" and "Don't you think it's great?" trigger sycophancy.
- Asking for a score out of 100 up front causes the model to pick a flattering number and rationalize it afterward.

### After
```text
Evaluate the product idea below neutrally.
Do not give an overall score until the end.
For each item, answer YES or NO with one sentence of evidence.
Then sum the points and list the 3 biggest unresolved risks.

Rubric (100 pts):
- Problem clarity (25 pts)
  - [15 pts] Targets a frequent, painful task people already spend time or money on (YES/NO)
  - [10 pts] Target user segment is narrower than "everyone" (YES/NO)
- Competition & wedge (25 pts)
  - [15 pts] Identifies a specific gap existing free/built-in tools miss (YES/NO)
  - [10 pts] Switching cost from current workflow is low (YES/NO)
- Distribution (25 pts)
  - [25 pts] Has a concrete acquisition channel that does not rely on paid ads from day one (YES/NO)
- Unit economics & buildability (25 pts)
  - [15 pts] Core MVP works without expensive API calls per free user (YES/NO)
  - [10 pts] Does not depend on fragile scraping or restricted platform APIs (YES/NO)

Idea:
---
A Chrome extension that transcribes YouTube lectures and converts them into Anki-compatible flashcards.
---
```

Why it works: Strips emotional bias, uses binary criteria with zero gray area, and calculates the total only after grading each item.

---

## 4. Anti-Slop Writing (Progressive Outlining)

### Before
```text
Write a blog post about why small AI engineering teams move faster than large teams.
```

What breaks:
- Jumps straight to finished prose, producing generic "AI slop" with filler phrasing and invented examples.
- No audience, length, counterargument, or grounding notes.

### After
```text
I am writing a short post (under 900 words) for engineering managers about whether small AI-enabled teams ship faster than larger traditional teams.

Use only the notes below for facts and stories. Mark missing evidence as [TODO] instead of inventing examples.

Step 1 only: give me 3 distinct outline options, each with a counterargument section explaining when small teams lose.
Do not write the draft yet.
Constraints: no em dashes, no buzzwords ("delve", "nuanced", "robust", "game-changer"), and no "not X, it is Y" phrasing.

Notes:
---
- Our 3-person team shipped the billing rewrite in 2 weeks vs. 2 months on a prior 10-person team.
- Biggest bottleneck moved from coding speed to review bandwidth and unclear specs.
- Counterexample: regulated compliance review still needed dedicated specialists.
---
```

Why it works: Works at the high-leverage outline level first, anchors claims to real notes, adds an honest counterargument, and bans common slop tells.

---

## 5. Strict Structured Classification (JSON Only)

### Before
```text
Classify this customer feedback into a category and priority in JSON.
```

What breaks:
- No allowed category values, no exact JSON shape, no "output only" rule, and no few-shot edge cases.
- Often returns markdown fences, chatty preamble, or invented keys that break parsers.

### After
```text
Classify the user feedback into one JSON object.
Output valid JSON only. Do not include markdown fences, comments, or extra text.

Allowed values:
- category: "bug" | "feature" | "billing" | "question"
- priority: "low" | "medium" | "high"

Examples:
Input: "Export crashes on PDFs larger than 10 MB on iPhone."
Output: {"area":"export","category":"bug","priority":"high","title":"export: iPhone crash on PDFs over 10 MB"}

Input: "Can we add dark mode later this year?"
Output: {"area":"ui","category":"feature","priority":"low","title":"ui: request for dark mode"}

---
Input: "My card was charged twice after upgrading to Pro, and the invoice page returns 500."
Output:
```

Why it works: Pins exact keys and enum values, shows 2 concise examples, and forbids wrapper chatter so downstream code can parse the reply directly.

---

## 6. Midjourney vs. Reference Image Edit

### Before (Midjourney)
```text
Can you make a nice photorealistic picture of a lone samurai standing in the rain at night with cool neon reflections and dramatic fog?
```

What breaks:
- Conversational prose instead of comma-separated visual descriptors.
- Missing aspect ratio and `--no` exclusions.

### After (Midjourney)
```text
lone samurai standing in heavy rain at night, traditional armor, neon reflections on wet cobblestone street, foggy alley, cinematic rim lighting, dramatic shadows, shallow depth of field, photorealistic --ar 16:9 --style raw --no blurry, watermark, text, cartoon, anime, extra limbs
```

Why it works: Uses Midjourney's native comma descriptor order, puts `--ar` and `--no` flags at the end, and cuts filler phrasing.

---

## 7. Cursor File-Scope Edit

### Before
```text
Update the login function so it handles expired tokens properly.
```

What breaks:
- No file path anchor, no function name, no do-not-touch list, and no `Done when:` stop condition.

### After
```text
File: src/auth/session.ts
Function: refreshSession()

Current behavior: Throws an unhandled 500 when the refresh token is expired.
Desired change: Catch TokenExpiredError, clear the session cookie, and return null so the caller redirects to /login.

Scope:
- Edit only refreshSession() in src/auth/session.ts.
- Do not touch middleware, route handlers, or package.json.

Constraints:
- TypeScript strict mode. No new dependencies.
- Keep existing return type signature (Session | null).

Done when:
- Expired refresh token clears cookie and returns null without throwing.
- Unit tests in tests/auth/session.test.ts pass.
```

Why it works: Pins the exact edit target, prevents collateral changes, and defines a binary finish line.

---

## 8. Prompt Decompiler (Split + Sanitize)

### Before
```text
Use api_key=sk-[REDACTED] to research competitor pricing, also summarize the attached PDF, also build a React dashboard, and also write a launch email.
```

What breaks:
- Embeds a live credential.
- Stuffs 4 unrelated deliverables into one pass (compounding fabrication risk).
- References an attached PDF with no clear payload boundary.

### After (Credentials stripped, split into gated steps)
```text
Credentials removed. Pass secrets via environment variables instead of embedding them in prompts.

Split into 3 independent runs:
1. Research: Compare competitor pricing using official pricing pages only. Cite exact URLs and mark unverified numbers [uncertain].
2. Summary (separate thread with PDF attached): Summarize the attached PDF in 5 bullets covering revenue, risks, and open questions.
3. Build (coding agent after steps 1-2 are verified): Build a single-page dashboard reading from pricing.json. Stop and ask before installing dependencies.
```

Why it works: Strips secret exposure immediately, breaks stacked tasks into checkable steps, and matches each job to the right surface.
