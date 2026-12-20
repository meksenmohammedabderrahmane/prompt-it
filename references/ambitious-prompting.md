# Ambitious Prompting

Why small prompts produce small gains, and how to push strong models past incremental tweaks.

## The Core Problem

If you ask an AI to "make this faster" on a job that takes 13 minutes, shaving 1 second satisfies the prompt. The model hunts on the margins because you asked for a marginal win.

When you ask for a huge jump (for example "100x faster" or "cut half this codebase without breaking anything"), marginal tweaks clearly fail the brief. The model is forced to question the architecture, caching, parallelism, and core assumptions from the ground up.

## Three Core Moves

### 1. Set Extreme Targets
Ask for outcomes that feel slightly unreasonable when you want real breakthroughs instead of polish:
- "Make this 100x faster without changing external behavior."
- "Delete half of this codebase while keeping every feature and test passing."
- "Turn every bug we have hit in this repo into a regression test."

### 2. Anchor Possibility
Models settle early when they assume a problem has no big win left. Framing the win as already discovered keeps them searching deeper:

```text
A strong engineer looked at this code and told me there is a 10x runtime
speedup somewhere in here, but I cannot find it.
Find the biggest structural gains you can. Benchmark before and after.
```

Even if 10x does not exist, this framing regularly turns up 2x to 6x wins (or larger) that "how can we optimize this?" misses.

### 3. Pair With Autonomous Verification
Ambitious passes take longer and involve many dead ends. Always combine them with:
- A real benchmark, test suite, or measurable check
- Explicit permission to keep iterating until gains are proven or all credible hypotheses are exhausted
- A requirement to report exact before/after numbers and rollback anything that regresses or breaks behavior

## Four Dimensions of Ambition (When Goals Are Not Numeric)

Speed is easy to measure. Quality is fuzzier. Borrow these four dimensions (from Felix Rieseberg's framework on ambitious prompting) when pushing beyond numeric metrics:

| Dimension | Question to Force in the Prompt | Example |
| --- | --- | --- |
| **Speed** | How do we make this orders of magnitude faster? | "Drop preview latency from minutes to seconds." |
| **Altitude** | What is the real end outcome, not just this task? | "Forget speeding up this export script; how do we eliminate the wait entirely for the user?" |
| **Depth** | What questions would a top domain expert ask here? | "I am not an audio engineer. Ask and answer the questions a top sound designer would care about to make this 100x better." |
| **Range** | What tools or ideas from outside fields apply? | "Look outside standard web dev patterns (game engines, compilers, video codecs, databases) for solutions." |

## Handling "I Don't Know What Good Looks Like"

You do not need domain mastery to prompt ambitiously. Be explicit about the gap.

Felix Rieseberg's 4-part Depth meta-prompt works especially well because it asks for **deeper**, not **bigger** (avoiding scope bloat while raising rigor):

```text
I want a deeper version of this task, not a bigger one. Before rewriting it:
1. Say what a top professional in this field would do here that I am not asking for.
2. Name the rawest material they would start from instead of what has already been digested for me.
3. Name the specific methods and tools they would use.
4. Say what, other than you or me, would show the result is right.
Then rewrite my prompt to ask for exactly that.
```

Source: [How to be more ambitious](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) by Felix Rieseberg.

Alternative direct execution version when you already want the agent to proceed:

```text
I want to make [area] 100x better, but I do not know what separates amateur
work from world-class work here.
1. Define the criteria a top practitioner would use.
2. Audit our current implementation against those criteria.
3. Propose and execute the highest-leverage upgrades.
4. Show a concrete way for me to verify the improvement (samples, tests, or A/B list).
```

## Guardrails

- **Always verify.** Big targets without tests invite silent regressions or fabricated metrics.
- **Measure first, optimize second.** Require baseline measurements before changing code.
- **Keep scope reversible.** Run large refactors on a clean branch or worktree.
- **Run more than one pass.** After a structural win lands, a second ambitious pass often uncovers the next bottleneck.
