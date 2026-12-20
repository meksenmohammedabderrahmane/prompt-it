# Ready-to-Use Prompt Templates

Copy, fill in the brackets, and delete any line you do not need.

## 1. Codebase Onboarding Q&A

```text
Explain how [module / feature / class] works in this repo.
Include:
- Where it is defined and how it is instantiated (cite real call sites)
- Key data flow from entry point to output
- Why it looks the way it does (check git history for major design changes)
Do not edit any files.
```

## 2. Plan First, Code After Approval

```text
Task: [goal]
Context: [relevant files, constraints, bugs, or design notes]

Explore the codebase first. Do not edit files yet.
Return a short plan covering:
- Files to change and why
- Edge cases or risks
- Exact verification steps (tests, build, manual check)
Wait for my approval before writing code.
```

## 3. Ambitious Speed / Architecture Pass

```text
Target: Make [component / workflow] 100x faster (or find the biggest structural speedup possible).
A strong engineer already found a 10x improvement here, though I do not know where.

Rules:
- Measure the baseline first and record numbers.
- Skip marginal micro-tweaks; look at architecture, caching, batching, parallelism, and wasted work.
- Preserve existing behavior and run tests after every change.
- Report before/after timings and revert anything that does not clearly win.
```

## 4. Ambitious Quality Pass (When You Are Not the Domain Expert)

```text
I want to make [area] dramatically better, but I am not an expert in [domain]
and do not know what separates average work from top-tier work.

1. List the concrete criteria a top [domain] practitioner would use.
2. Audit our current [file / output / flow] against those criteria.
3. Implement the highest-impact improvements.
4. Show me a clear way to verify the result (tests, screenshots, or before/after comparison).
```

## 5. Steered General Prompt

```text
Role: [who the model should act as]
Task: [specific deliverable]
Audience: [who reads this]
Tone: [direct, neutral, concise, etc.]
Format: [exact structure and length cap]

Constraints:
- Do not [banned behavior / phrase / tool / format]
- Do not include preamble or filler

Input:
---
[paste source material]
---
```

## 6. Strict Structured Output (JSON Only)

```text
Analyze the input below and return valid JSON only.
Do not include explanations, greetings, or markdown code fences.

Required shape:
{
  "summary": "one short sentence",
  "category": "bug | feature | question",
  "priority": "low | medium | high",
  "action_items": ["string"]
}

Input:
---
[paste input]
---
```

## 7. Interview Mode (Gather Missing Context First)

```text
I need [deliverable] for [goal].
Before drafting, interview me to gather the missing details
(audience, context, constraints, tone, must-haves, and things to avoid).
Ask one question at a time.
When you have enough information, say "I have enough" and write the deliverable.
```

## 8. Neutral Critique With Objective Rubric

```text
Evaluate the attached [idea / story / plan / code] neutrally.
Do not give an overall score until the end.
For each criterion, write YES or NO and one sentence of evidence.
Then sum the total score and list the 3 highest-impact fixes.

Rubric (100 pts total):
- [25 pts] Category A
  - [10 pts] [Binary YES/NO test]
  - [15 pts] [Binary YES/NO test]
- [25 pts] Category B
  - [25 pts] [Binary YES/NO test]
- [25 pts] Category C
  - [25 pts] [Binary YES/NO test]
- [25 pts] Category D
  - [25 pts] [Binary YES/NO test]

Material to evaluate:
---
[paste neutrally; omit hints about who wrote it or whether you like it]
---
```

## 9. Progressive Outlining (No AI Slop)

```text
I am writing [article / memo / script] for [audience] about [topic].
Use only the facts in my notes below (mark any gap as [TODO] instead of inventing claims).

Step 1 only: give me 3 distinct outline options, including a counterargument section.
Do not write the draft yet.
Do not use em dashes, buzzwords ("delve", "nuanced", "robust"), or "not X, it's Y" phrasing.

Notes:
---
[paste notes]
---
```

## 10. Grounded Research Prompt

```text
Research question: [neutral question]
Context: [my situation, location, constraints, budget, timeline]
Preferred sources: [official docs, peer-reviewed studies, gov agencies, or forums for lived experience]

Read multiple sources, flag outdated claims or source conflicts, and cite exact URLs.
Think hard before summarizing tradeoffs and recommendations.
```

## 11. Simple App Spec (Goal / Input / Output)

```text
Build a single-page web app with no external backend.
Goal: [what problem it solves or what makes it fun]
Inputs: [buttons, fields, clicks, shortcuts, or uploaded files]
Outputs: [exact screen updates, calculations, charts, or animations]
Keep the UI clean and responsive. After building, verify every input flow works.
```

## 12. Data Analysis (Code Execution)

```text
Use code execution to analyze the attached [CSV / spreadsheet] carefully.
Questions to answer:
1. [specific metric or comparison]
2. [biggest changes or outliers over time]
Plot only the most interesting trends clearly with labeled axes.
Summarize the numbers and flag any data quality gaps or assumptions.
```
