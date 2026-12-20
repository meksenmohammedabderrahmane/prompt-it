# Prompt Evals

Use these scenarios to verify whether rewriting a prompt with `prompt-it` actually beats a plain baseline prompt.

## How to Run an A/B Eval

1. Pick a scenario from [scenarios.json](scenarios.json).
2. Run the **baseline** prompt in a fresh session (Model A).
3. Rewrite the task using `prompt-it` (or use the `prompt_it_hint`) and run it in a second fresh session (Model A, clean context).
4. In a **third fresh session**, paste both outputs anonymously labeled Output X and Output Y (randomize order so position bias cancels out).
5. Grade both against the scenario's binary `rubric` items. Answer YES or NO for each item first, then sum the score at the end.

Never let the model that generated Output Y grade Output X vs. Output Y in the same conversation thread.

## Quick Rubric Prompt

```text
Grade Output X and Output Y independently against the rubric below.
Do not pick a winner or give totals until every item is scored.
For each item, answer YES or NO with one short quote as evidence.
Then sum the total points for Output X and Output Y.

Rubric:
---
[paste rubric items from scenarios.json]
---

Output X:
---
[paste output]
---

Output Y:
---
[paste output]
---
```
