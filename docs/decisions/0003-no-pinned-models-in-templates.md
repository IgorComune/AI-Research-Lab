# 0003 — Templates do not pin a model

- **Status:** accepted
- **Date:** 2026-12-15

## Context

The first dry run of `tech-lead` used `model: extra-large`. On this account that alias
mapped to a model that required additional usage credits. The agent stopped at an
interactive prompt and never started work, which an orchestrator cannot recover from.

## Decision

Templates do not set `model`. Agents use the harness default. The tech-lead overrides with
`--model` only when it knows the alias is available.

## Consequences

- Teams start reliably on any account where the harness works.
- Per-role model tuning (cheap models for docs, strong models for review) is an explicit,
  per-run choice instead of a hidden default.
