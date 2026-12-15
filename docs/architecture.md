# Architecture

This lab runs **autonomous LLM agents** as isolated containers orchestrated by
[Scion](https://github.com/GoogleCloudPlatform/scion), with a hub that handles identity,
messaging, templates and agent lifecycle.

## Runtime view

```mermaid
flowchart LR
    U["Human requester"]
    subgraph Hub["Scion Hub"]
        T[("Templates + skills")]
        M[("Messages + artifacts")]
    end
    L["tech-lead (orchestrator)"]
    subgraph Team["Worker agents (one container each)"]
        direction TB
        A["software-architect"]
        E["engineer / game-dev / ml-engineer"]
        Q["qa-engineer"]
        R["code-reviewer"]
    end
    W[("Shared workspace (git)")]
    U -->|"objective, approvals"| L
    T -.->|provisions| L
    T -.->|provisions| Team
    L -->|"scion start --type role"| Team
    Team -->|"reports"| M
    M -->|"report ready"| L
    L -->|"final report"| U
    Team --- W
    L --- W
```

## Building blocks

| Concept | What it is in this lab |
|---|---|
| **Harness** | The agent runtime CLI inside each container. Here it is always **Claude Code** (`--harness claude`) |
| **Template** | A role blueprint: `scion-agent.yaml` + `agents.md` + `skills/`. Source in [`scion-templates/`](../scion-templates) |
| **Skill** | A reusable instruction pack (agentskills.io format). Canonical source in [`skills/`](../skills), copied into templates by `scripts/sync-skills.sh` |
| **Orchestrator** | `tech-lead`: the only agent a human starts. It staffs and coordinates the workers |
| **Message mode** | `tree`: agents talk freely inside their own creation tree and are isolated from other teams |
| **Program directory** | Per-objective folder with charter, plan, briefs and reports. Files are the source of truth, and messages carry pointers |

## Team workflow (tech-lead)

```mermaid
flowchart TD
    I[Intake: charter.md] --> D[Team design: domain → roles → pattern]
    D --> P[plan.md + ownership.md]
    P -->|"over 4 workers or cloud/GPU"| AP{"Requester approval"}
    AP --> X
    P --> X["Briefs → start workers"]
    X --> V["QA + code review (max 2 fix rounds)"]
    V --> G[Integrate + quality gate]
    G --> F[final-report.md → requester]
```

## Operations layer

| Concern | Mechanism | Evidence |
|---|---|---|
| Lifecycle | suspend/resume keeps the session, stop/resume resets it, reincarnate uses a handoff file | [003](../experiments/003-scion-operations/README.md) |
| Events | `scion schedule` (one-shot and recurring) with `--wake` | 003 |
| Human in the loop | Approval gates before spending, deploys, pushes and deletions | 003, [ADR 0004](decisions/0004-fallbacks-for-disabled-hub-experiments.md) |
| Cost and observability | `scripts/team_report.py` (active agent-time), `scion look`; OTel export planned | 003, [004](../experiments/004-orchestration-patterns/README.md) |
| Delivery | Scion artifacts for reports; branch → PR → CI → merge for code | 003 |

## Design principles

1. **One orchestrator, many specialists.** The lead integrates, and each path has a single writer.
2. **Files over messages.** Briefs and reports are files. Messages only point to them.
3. **Evidence over claims.** Reports include the commands that were run. The lead re-verifies key claims.
4. **Right-sized teams.** 2-4 workers by default, and approval is required above that.
5. **Human in the loop** for spending, deploys, commits and pushes.

See [`decisions/`](decisions) for the reasoning behind these choices.
