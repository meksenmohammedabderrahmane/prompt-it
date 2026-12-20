# Tool Profiles: General, Reasoning, and Local LLMs

Load this file when tailoring a prompt to a specific LLM family or local runner. Do not hardcode brittle version numbers; apply durable family rules and use the Model Recency Gate when exact slugs or parameters matter.

## Model Recency Gate

When a user asks for the "latest" model, names an unfamiliar model, or needs exact API settings:
1. Check official provider docs if retrieval/browsing is available.
2. Distinguish the **consumer app** (UI pickers) from the **API / agent harness** (parameters, tool support).
3. Prefer durable family-level rules over hardcoded version claims.
4. If docs cannot be checked, say model-specific details are unverified and never invent slugs, context sizes, or parameters.

## Claude Family
- Clear, direct instructions; explain *why* when the reason affects judgment.
- Use XML tags (`<context>`, `<task>`, `<constraints>`, `<examples>`, `<output_format>`) for mixed-content prompts.
- On long context, place source documents **before** the query and wrap each document with descriptive tags.
- Current adaptive-thinking models: set effort in the API/harness outside the prompt rather than writing manual thinking budgets or hidden-CoT requests.
- Guard against over-scoping on strong agentic tiers: `"Deliver only what was asked. Do not add unrequested abstractions or refactors."`

## OpenAI GPT Family (ChatGPT, Codex, API)
- Start lean and omit irrelevant sections. Pair goal, context, constraints, approval boundaries, and observable acceptance criteria.
- Keep API/UI settings (reasoning effort, verbosity, surface-specific modes) in a setup note **outside** the copyable prompt.
- Ask for conclusions, assumptions, evidence, and verification checks instead of hidden reasoning.
- On smaller/fast tiers, narrow the task and lock the output contract tightly. On flagship tiers, emphasize decision criteria and evidence requirements.

## Reasoning-Native Models (o-series, DeepSeek-R1, Qwen Thinking Mode)
- Keep instructions **short, crisp, and zero-shot first**.
- **Never** add `"think step by step"` or manual reasoning scaffolding; these models already reason internally and scaffolding degrades output.
- State the goal, essential constraints, inputs, and done criteria only.
- On DeepSeek-R1 / models that emit `<think>` tags: add `"Output only the final answer with no thinking tags"` if clean output is needed.

## Gemini Family
- Leverage large context windows for multi-document and multimodal inputs.
- Guard against citation drift: `"Cite only sources you are certain of. If uncertain, write [uncertain]."`
- Lock strict formats with a concrete labeled example, since output can drift on complex schemas.
- For grounded Q&A: `"Base your answer only on the provided material. Do not extrapolate."`
- Control reasoning depth via the tool's thinking setting, not prose CoT steps.

## Grok / xAI Family
- Keep prompts outcome-focused: Goal, Context/Input, Constraints, Tools/Permissions, Done.
- For current facts, explicitly instruct the tool to use web/X search and cite sources (do not assume live knowledge without search enabled).
- For long tool loops, define stop conditions, retry limits, and stable front-loaded instructions for cache reuse.
- Never put API settings or secrets inside the copyable prompt.

## Qwen Instruct & OpenAI-Compatible APIs (incl. MiniMax)
- Crisp role definition + explicit JSON/schema examples work very well.
- Shorter, tightly scoped prompts outperform sprawling nested instructions.
- On models that may output `<think>` tags, explicitly suppress them when downstream code parses the output.
- Check provider-specific parameter bounds (for example, some providers clamp temperature to `[0, 1]`).

## Ollama & Local Open-Weight Models (Llama, Mistral, Qwen local, CodeLlama)
- **Always confirm which model is loaded** before writing a detailed prompt; sizes and fine-tunes behave very differently.
- Output the **system prompt** explicitly so the user can drop it into a `Modelfile` or runner config.
- Use short, flat structure (avoid deep XML nesting or multi-page instructions).
- Be more explicit than with frontier cloud models.
- Suggested starting temperature note (outside prompt): `0.1` for code/structured output, `0.7` to `0.8` for creative brainstorming.
- Suggest coding fine-tunes (for example Qwen Coder or CodeLlama variants) for coding tasks instead of general chat models.
