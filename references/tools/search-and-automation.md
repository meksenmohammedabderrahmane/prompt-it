# Tool Profiles: Research, Orchestrators, and Workflow Automation

Load this file for search engines, multi-agent research/deliverable tools, headless CLI pipelines, and automation platforms.

## Search AI (Perplexity / Web-Enabled Chat)
- Name the task mode explicitly: **search**, **analyze**, **compare**, or **verify**.
- Specify trusted source types (official docs, regulatory agencies, peer-reviewed papers) or forums when you want lived experience.
- Add grounding: `"Cite exact URLs. Flag outdated pages, conflicting sources, and anything you cannot verify as [uncertain]."`

## Multi-Agent Orchestrators (Deep Research, Manus, etc.)
- Describe the **final artifact** (report, CSV, comparison table, slide outline, code repo), not a step-by-step search script. They decompose internally.
- Approve or refine the research plan before launching long runs.
- Require source quality rules and verification checkpoints, because errors compound across multi-step runs.
- Ask the agent to explicitly flag low-confidence claims and assumptions.

## Workflow Automation (Zapier, Make, n8n)
- Write specs sequentially:
  `Trigger [app + event] -> Filter/Transform -> Action [app + exact field mapping]`
- Number every step and name the exact fields passed from step N to step N+1.
- Handle auth cleanly: `"Assumes [service] is already connected; do not include API keys."`
- Include failure behavior (retry limit, dead-letter notification, or skip on missing field).

## Headless CLI / SDK Pipelines (`-p`, JSON mode, CI)
- Treat the agent like a composable Unix utility:
  - Pipe concrete input (`git status`, logs, JSON, diffs) into the prompt.
  - Restrict allowed tools explicitly to the minimum safe set.
  - Request strict machine-readable output (`JSON only`, exact schema, no markdown fences or prose).
  - Set deterministic failure handling (what to emit when required info is missing or ambiguous).
