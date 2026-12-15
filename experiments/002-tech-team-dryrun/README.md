# Experiment 002: Generalist tech-team dry run

- **Date:** 2026-12-15 · **Requester:** `claude-first` · **Harness:** Claude Code
- **Question:** can the `tech-lead` template take a plain objective and autonomously assemble, run and verify its own agent team?
- **Result:** ✅ **Yes.** The objective was delivered in about 5 minutes (22:03–22:09 UTC) with 2 workers, 54 passing tests, all 4 acceptance criteria met, and no human intervention.

## Setup

- 10 role templates and 4 skills from [`scion-templates/`](../../scion-templates) and [`skills/`](../../skills), synced to the Scion Hub.
- Objective: [`objective.md`](objective.md), a small stdlib-only Python CLI (`unitconv`) with a budget of at most 2 workers.

## What the lead did on its own

1. Wrote [`charter.md`](program/charter.md), [`plan.md`](program/plan.md) and [`ownership.md`](program/ownership.md) following the `team-assembly` skill.
2. Classified the objective as *library/CLI* and staffed **software-engineer** (medium model) and **qa-engineer** (small model).
3. Wrote self-contained [briefs](program/briefs/) and started the workers. QA started only after the engineer reported.
4. Did the code review itself ([`lead-code-review.md`](program/reports/lead-code-review.md)) to stay within budget, re-ran the evidence, and wrote [`final-report.md`](program/final-report.md).
5. Stopped its workers and reported back by message.

## Verification by the requester

The requester re-ran the evidence independently:
`PYTHONPATH=src python3 -m unitconv 100 C F` printed `212.0 F` (exit 0), a cross-dimension conversion exited with 2, and `unittest` reported `Ran 54 tests ... OK`.

## Findings

| Topic | Observation |
|---|---|
| Autonomy | The full charter → staffing → QA → report loop ran with no human step |
| Spec quality | The lead caught a defect in the requester's objective: it said "6 length units" but listed 5. It recorded decision D1 and asked for confirmation instead of guessing |
| Cost control | It respected the 2-worker budget by folding code review into the lead role, and it chose smaller models for simpler roles |
| Shared workspace | The lead noticed files changing outside its ownership (written by another session) and correctly left them alone |
| Template bug found | The first attempt stalled because `model: extra-large` needed extra credits. Fixed by [ADR 0003](../../docs/decisions/0003-no-pinned-models-in-templates.md) |

## Lessons

1. A real smoke run is mandatory. Format validation did not catch the model-alias stall.
2. Acceptance criteria in the objective drive quality: QA built an independent oracle from them.
3. For tiny objectives the team overhead dominates. The skill already allows the lead to work alone when that is faster.
