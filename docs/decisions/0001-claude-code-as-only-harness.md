# 0001 — Claude Code as the only agent harness

- **Status:** accepted
- **Date:** 2026-12-15

## Context

Scion supports several harnesses (Claude Code, Gemini CLI, Codex, OpenCode and others).
Mixing harnesses adds variables (tool sets, auth, prompts) that make early experiments
harder to compare.

## Decision

All agents in this lab run on the **Claude Code** harness (`--harness claude`).

## Consequences

- Experiments isolate orchestration effects from harness differences.
- Cross-vendor comparisons are out of scope for now. The template design ("roles, not
  models") keeps them possible later without new templates.
