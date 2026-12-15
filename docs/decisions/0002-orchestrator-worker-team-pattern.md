# 0002 — Generalist orchestrator–worker team

- **Status:** accepted
- **Date:** 2026-12-15

## Context

The goal is to hand an agent a high-level technology objective (Python, Rust, C++, C#,
games, AI/ML) and have it assemble a suitable team, the way a tech lead would in an IT
organization.

## Decision

- One orchestrator template (`tech-lead`) plus nine **role** templates that mirror common
  IT roles: architect, software engineer, game developer, ML engineer, QA, code reviewer,
  DevOps, researcher and technical writer.
- Domain knowledge (language toolchains, engines, ML practice) lives in **skills**, not
  in separate per-language templates, so a single `software-engineer` covers Python, Rust,
  C++ and C#.
- Workers report to the lead. They do not coordinate peer to peer unless a brief says so.
- `message_mode: tree` isolates each team's conversations from other teams.

## Alternatives considered

- **Per-language templates** (python-dev, rust-dev, ...): more templates to maintain and
  duplicated process instructions. Rejected.
- **Fully peer-to-peer swarm:** harder to bound cost and to assign ownership. Rejected for now.

## Consequences

- Adding a stack means editing the `language-playbooks` skill, not creating templates.
- The lead is a single point of coordination. Its quality determines team quality.
