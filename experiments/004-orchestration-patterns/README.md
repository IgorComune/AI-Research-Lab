# Experiment 004: Orchestration patterns

- **Date:** 2026-12-15 · **Coordinator:** `claude-first` · **Harness:** Claude Code
- **Goal:** observe the three core multi-agent patterns with real runs and decide when to use each.

## Patterns observed

| Pattern | Where it ran | Shape | Wall time | Agent-time |
|---|---|---|---|---|
| **Pipeline** (sequential handoff) | [Experiment 002](../002-tech-team-dryrun/README.md) | lead → engineer → QA → lead | about 5 min | 2 workers, about 3 min |
| **Fan-out / fan-in** (parallel) | This experiment | coordinator → 2 researchers in parallel → coordinator | **1m11s** (22:33:05 → 22:34:16) | 2m05s |
| **Author / reviewer** | [Experiment 002](../002-tech-team-dryrun/program/reports/lead-code-review.md) | engineer writes, lead reviews, QA verifies independently | included in 002 | |

**Fan-out speedup:** 2m05s of agent work finished in 1m11s of wall time, about **1.8×**. Both
researchers started within 1 s of each other and finished 14 s apart.

## Fan-out run

Two `researcher` agents got independent questions with a 5-minute time box:

| Agent | Question | Outcome |
|---|---|---|
| `research-a2a` | Agent2Agent (A2A) protocol: status, SDKs, A2A vs MCP vs Scion | [findings-a2a.md](findings-a2a.md): A2A spec v1.0.1 (Linux Foundation), Python `a2a-sdk` 1.4.1. **Don't adopt it inside Scion. Align task states with A2A and pilot it only as an edge gateway** |
| `research-otel` | Observability for LLM agents (OpenTelemetry GenAI) | [findings-otel.md](findings-otel.md): the GenAI semantic conventions are v0.1.0 and still in Development, with no cost attribute. **Turn on Claude Code's OTel export for each agent** |

The coordinator checked key claims against primary sources: `a2a-sdk` 1.4.1 on PyPI
(2026-12-08), `semantic-conventions-genai` v0.1.0 (2026-11-21), and Langfuse at about 38.7k stars.

## When to use which

| Use | Pattern | Why |
|---|---|---|
| Phases depend on earlier output (design → build → test) | Pipeline | Each brief can point at real artifacts, and errors surface at the handoff |
| Independent questions or components | Fan-out | Wall time is roughly the slowest worker, not the sum |
| Correctness or security matters | Author/reviewer (max 2 rounds) | An independent check catches what the author misses. In 002, QA built its own oracle |
| Unknown technology | Spike first (fan-out of researchers) → decision → pipeline | Cheap evidence before an expensive build |

## Lessons

1. Fan-out needs **disjoint ownership**: each researcher owned exactly one file, so the shared workspace caused no conflicts.
2. The coordinator is the bottleneck: fan-in, verification and consolidation are serial work.
3. Parallel agents start nearly instantly (about 1 s apart), so fan-out overhead is negligible for this team size.
