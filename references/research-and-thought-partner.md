# Research, Context, and Thought Partnership

How to reason well with modern models, gather reliable information, kill sycophancy, and write without AI slop.

## 1. Context Hygiene

Think of an AI model as a smart new grad with no implicit knowledge of you or your project. Put yourself in the reader's shoes: would someone receiving these instructions actually know enough to do a great job?

- **Load what matters:** Models can handle very large context windows (hundreds of thousands of words). Do not hesitate to attach full docs, specs, quotes, notes, or transcripts when the decision depends on them.
- **Keep unrelated topics separate:** Old chat history stays in context and quietly shapes future replies. Start a new thread whenever you switch to a completely different topic or recipient.
- **Let desktop/coding agents discover context selectively:** Point them at the right scoped folder so they pull in only relevant files as needed.

## 2. Choose the Right Grounding Mode

| Mode | Best For | Limits to Watch |
| --- | --- | --- |
| **Pre-trained knowledge** | Stable common facts, concepts, drafts, general advice | Frozen at knowledge cutoff; weaker on niche/rare topics and non-English tails; can reflect common misconceptions |
| **Web search** | Current events, local/live info, specific recent topics | Biased toward popular sites (Reddit, Wikipedia, forums, blogs) and may pull outdated pages; main model often reads summaries rather than full pages, so verify citations |
| **Deep research** | Multi-dimension questions needing synthesis of dozens of sources | Slow (minutes); usually must be triggered explicitly; approve or refine the research plan before launching |

Tips for web search and deep research:
- **Steer source quality explicitly.** If you want rigor, ask for official organizations, primary docs, or peer-reviewed studies. If you want lived experience, ask for forums or user reports.
- **Verify cited claims** when stakes matter, since summary layers can misstate the source page.
- **Use classic search engines** when you just want a link, a store page, or raw un-synthesized results.

## 3. Reasoning on Hard Tasks

Do not treat modern models only like search boxes. Give them real multi-document tradeoffs and time to think:
- Upload all relevant inputs (contracts, quotes, specs, logs, constraints).
- Tell the model to "read everything and think hard before answering" (or enable thinking/reasoning mode).
- Use the strongest current model available for genuinely hard reasoning tasks. Models have jagged intelligence: strong on some tasks, surprisingly weak on others, and the best model shifts over time.

## 4. Beat Sycophancy

Models trained on human feedback strongly prefer agreeing with users. Any hint of your preference tilts the answer.

- **Prompt neutrally:**
  - Bad: "Don't you think remote work is better than office work?"
  - Good: "How does productivity compare between remote and in-office work? Weigh evidence for both sides."
  - Bad: "I have a great idea: X. Critique it."
  - Good: "Evaluate idea X objectively using the rubric below."
  - Bad: "Find all positive metrics from this quarter."
  - Good: "Analyze this quarter's performance, highlighting both strengths and weaknesses."
- **Do not ask for a total score first.** Asking "score this out of 100 and then explain" makes the model pick a flattering number and rationalize it backward.

## 5. Build Objective Rubrics

Good rubrics turn mushy opinions into binary checks that force honest grading:
- Break judgment into explicit categories with point weights.
- Inside each category, write **true/false (yes/no)** criteria with zero gray area.
- Require the model to **evaluate every criterion first, assign points, and sum the total last**.
- If you do not know the right criteria, brainstorm the rubric with the model first before grading.

Example skeleton:
```text
Grade the attached draft objectively.
Do not give an overall score until the end.
For each item, answer YES or NO with a 1-sentence reason backed by a quote.
Then sum the points.

Characters (25 pts):
- [10 pts] Every named character has an explicit goal (YES/NO)
- [15 pts] Two characters have conflicting goals (YES/NO)
...
```

Optional upgrade: **cross-model review.** Run the rubric in a second model (or fresh thread) to reduce blind spots and self-favoring bias.

## 6. Brainstorm Beyond Generic Averages

Because models predict likely text, plain prompts ("give me a workout plan") land in the safe, common-sense center (squats, push-ups). Push past generic lists with two habits:
1. **Supply odd or specific personal context** (real constraints, dislikes, environment, energy level, budget, timeline).
2. **Run option-feedback loops:**
   - Ask for 3 to 5 distinct options, not one answer.
   - Give concrete feedback on what you like, dislike, and forgot to mention.
   - Ask for a fresh batch shaped by that feedback.
   - Repeat 2 to 4 rounds before fleshing out the winner.

## 7. Progressive Outlining (Avoid AI Slop)

Jumping straight to a finished draft produces glossy but empty prose ("AI slop"). Common tells include heavy em-dash use, overused words ("delve", "nuanced", "robust"), forced lists of three, vague "not X, it is Y" lines, and inflated filler sentences.

Use progressive outlining instead because edits at the outline level change whole sections at once:
1. Feed your raw notes, evidence, or opposing views as context.
2. Ask for 3 distinct outline options (include a counterargument section when useful).
3. Pick and reshape the outline through feedback.
4. Expand approved headings into **bullet points only** and iterate again.
5. Only then expand the approved bullets into final prose.

## 8. Piece-by-Piece Editing

When revising existing text, avoid asking the model to rewrite a long piece all at once. Edit one sentence or paragraph at a time:
- Ask for 3 alternate phrasings (for example punchy, concise, conversational).
- Lock in one section before moving to the next.
- For whole-piece feedback, switch to an objective rubric (Section 5).
