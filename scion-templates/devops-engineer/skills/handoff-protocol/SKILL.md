---
name: handoff-protocol
description: >-
  File-based protocol for briefs, reports and status between a tech-lead and worker
  agents: program directory layout, brief template, report template, and message rules.
  Use when writing a brief, reporting results, or reading another agent's output.
---

# Handoff Protocol

Messages carry **pointers and one-line summaries**. Files carry **content**.
Messages can be lost or truncated; files are the source of truth.

## Program directory

The tech-lead creates one directory per objective (`<program>` = short kebab-case slug):

1. `/scion-volumes/<shared-dir>/<program>/` when a shared volume is mounted, else
2. `<workspace>/.team/<program>/` (git-ignored) when agents share the workspace.

```text
<program>/
├── charter.md        # goal, scope, acceptance criteria (lead)
├── plan.md           # team, phases, ownership (lead)
├── ownership.md      # path → owner (lead)
├── briefs/<agent>.md # one per worker (lead)
├── reports/<agent>.md# one per worker (that worker)
├── decisions.md      # ADR-style log (lead; others propose via report)
└── final-report.md   # consolidated result (lead)
```

Workers write **only** their own report plus the paths listed under "Owns" in their brief.

## Brief template

```markdown
# Brief: <agent-name> (<role>)
Program: <program> · Lead: <lead-agent-name>

## Task
<1-3 sentences: what to produce>

## Context
- Charter: <absolute path>
- Read first: <absolute paths / URLs>
- Decisions already made: <list>

## Owns (may write)
- <absolute paths or branch name>

## Boundaries
- Do not modify anything outside "Owns". No commits unless stated. Do not start agents.
- Time box: <e.g., 30 min>. If blocked longer than 10 min, report the blocker.

## Definition of done
- [ ] <testable criterion>
- [ ] Report written to <program>/reports/<agent-name>.md

## When done
Message the lead: report path + one-line outcome. Then signal completion.
```

## Report template

```markdown
# Report: <agent-name>
Status: done | partial | blocked
## Outcome
<3-5 lines>
## Deliverables
- <path or branch> - <what it is>
## Verification
<commands run and their results; tests passed/failed>
## Decisions proposed
<anything the lead should record>
## Risks / follow-ups
<open issues>
## Environment notes
<tools that failed, missing dependencies, surprises>
```

## Message rules

- Worker → lead: `report ready: <path> - <one-line outcome>`.
- Questions go to the lead, not to other workers, unless the brief names a peer.
- Never paste large content into messages; write a file and send the path.
- Reports state facts. Do not claim tests passed unless you ran them.
