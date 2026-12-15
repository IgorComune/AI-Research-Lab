# 0004: Fallbacks for disabled hub experiments

- **Status:** accepted
- **Date:** 2026-12-15

## Context

Decision cards, command approvals, webhook triggers and the token usage ledger are Scion
**hub experiments**. On this lab's Hub they are disabled (experiment 003). Team templates must
still work on any Hub.

## Decision

| Capability | Preferred (hub experiment) | Fallback used by the templates |
|---|---|---|
| Human approval | `--decisions` / `--command-request` | Chat question with labeled options + "waiting for user" status, recorded in `decisions.md` |
| Event-driven work | `scion trigger` webhooks | `scion schedule create` / `create-recurring` |
| Cost tracking | `scion usage` | Active agent-time via `scripts/team_report.py`, with Claude Code OTel export planned |

## Consequences

- Teams behave the same on any Hub. They gain richer UX when an experiment is turned on.
- Approvals are less structured (free text), so the lead must record each answer explicitly.
