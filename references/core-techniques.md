# Core Prompting Techniques

Foundational building blocks for clear, controllable prompts across any LLM or agent.

## Steer, Do Not Just Command

A bare command ("summarize this", "reply to this email", "write an ad") forces the model to guess length, focus, tone, and audience. Steering removes guesswork.

Include these four elements whenever the output matters:
- **Role:** Who the model should act as (for example, "customer support lead", "senior backend reviewer").
- **Audience:** Who will read the output (for example, "ops managers at mid-size companies").
- **Tone:** Voice and posture (for example, "direct, factual, not salesy").
- **Format / Output:** Exact shape and length (for example, "4 bullets, under 150 words", "valid JSON only").

Example comparison:
- **Command:** `Reply to this customer complaint.`
- **Steer:** `You are a customer support lead. Reply to a paying user whose export failed twice. Acknowledge the issue, apologize briefly, confirm we are investigating, and commit to a follow-up within 24 hours. Under 150 words. Sign off as the Support Team.`

## Separate Instructions from Data

Use clean delimiters so the model never mixes up instructions with source text:
- Markdown headings (`## Instructions`, `## Input`)
- Triple dashes (`---`)
- XML-style tags (`<rules>`, `<draft>`, `<examples>`)

## Use Negative Constraints

Models often follow "do not" rules more reliably than vague positive guidance. State boundaries explicitly:
- **Length:** "Under 120 words." "Exactly 3 bullet points."
- **Style bans:** "Do not use em dashes." "No slang or humor." "Do not start with 'Welcome' or generic greetings."
- **Content bans:** "Do not suggest paid tools." "Do not include code; describe the approach only."
- **Banned cliches:** "Do not write 'limited access', 'thank you for your patience', or 'reply when I can'."

## Few-Shot Prompting

When format, classification rules, or edge cases are easier to show than describe, give 2 to 5 input/output examples. The model infers the pattern and stays consistent.

```text
Convert user feedback into one short ticket title under 60 characters.
Format: <area>: <brief description>
Return only the title.

Examples:
Feedback: Login is broken with Google on Safari.
Title: auth: Google login fails on Safari

Feedback: CSV export stops after the first 100 rows.
Title: export: CSV output truncated at 100 rows

---
Feedback: The keyboard stays open after tapping outside the login box.
Title:
```

## Structured Output

When output feeds code, a database, or a UI:
- Provide an exact schema or example JSON object.
- Explicitly forbid surrounding prose ("Output valid JSON only. No markdown fences, no commentary.").

## Chain Complex Tasks

Packing 10 jobs into one prompt causes dropped instructions and muddled output. Split multi-step workflows into sequential steps and verify each output before feeding it forward:
1. Generate a 5-heading outline (JSON or bullets).
2. Review and expand the approved outline into a draft.
3. Generate metadata, summaries, or downstream transforms from the approved draft.

## Reasoning Cues (Old vs. Modern Models)

- **Older models / raw non-reasoning APIs:** Asking to "think step by step" (chain of thought) helped prevent rushed errors on logic and math.
- **Modern reasoning models:** Built-in reasoning handles step ordering better on its own. "Think step by step" is mostly obsolete; instead, give full context and use "read everything and think hard before answering" or turn on thinking mode.

## Interview-Style Prompting

When you do not know what context the model needs, let the model ask you:

```text
I need [deliverable] for [goal].
Before writing anything, interview me to gather the missing context
(audience, constraints, tone, key facts, dos and don'ts).
Ask one question at a time.
Once you have enough information, say "I have enough" and produce the deliverable.
```

## Fresh-Context Self-Evaluation

Asking a model to grade what it just wrote inside the same thread produces biased praise. Open a fresh conversation instead, pass the text neutrally without saying an AI wrote it, and attach concrete grading criteria.

## Model Parameters (API Use)

- **Low temperature (0.0 to 0.3):** Deterministic, repeatable outputs (code, extraction, JSON schemas, classification, factual checks).
- **Higher temperature (0.7 to 1.0):** Varied, exploratory outputs (brainstorming, alternate phrasing, creative angles).

## Common Mistakes and Fixes

| Mistake | Symptom | Fix |
| --- | --- | --- |
| Too vague | Generic filler | Add role, audience, tone, format, length |
| Too many tasks in one prompt | Skipped requirements | Chain into separate verified steps |
| No examples or context | Wrong style or format | Add 1 to 3 examples or use interview mode |
| Ignored output shape | Extra chatter around JSON | Show exact schema and add "output only" |
| Assuming hidden memory | Forgotten facts | Repeat key facts or start cleanly with required context |
| Lazy short typing | Missing details | Voice-dictate the draft; typos do not hurt modern models |
