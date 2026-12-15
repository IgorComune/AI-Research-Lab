# AI Research Lab: Multi-Agent Orchestration with Google Cloud Scion

[![validate](https://github.com/IgorComune/AI-Research-Lab/actions/workflows/validate.yml/badge.svg)](https://github.com/IgorComune/AI-Research-Lab/actions/workflows/validate.yml)
![Scion](https://img.shields.io/badge/orchestration-Google%20Cloud%20Scion-4285F4)
![Harness](https://img.shields.io/badge/harness-Claude%20Code-D97757)
![Python](https://img.shields.io/badge/python-3.13-3776AB)
![License](https://img.shields.io/badge/license-MIT-green)

> 🇧🇷 [Leia em português](README.pt-BR.md)

A hands-on research lab where I learn **agentic AI engineering**. I orchestrate teams of
autonomous LLM agents with [Google Cloud Scion](https://github.com/GoogleCloudPlatform/scion),
design agent roles and skills, and run documented experiments on how multi-agent systems
plan, communicate, verify their work and fail.

The main deliverable so far is a **generalist "tech team" of agents**. You give the
`tech-lead` agent a high-level objective in Python, Rust, C++, C#, game development or AI/ML.
It assembles a right-sized team following standard IT roles and practices, then coordinates
the work and delivers a verified result.

## Highlights

- 🤖 **Autonomous team assembly:** an orchestrator agent classifies the objective, picks roles, writes briefs and launches worker agents in containers. No human steps are required.
- 🧩 **10 role templates + 5 reusable skills:** architect, software engineer, game developer, ML engineer, QA, code reviewer, DevOps, researcher, technical writer. Domain knowledge is packaged as [agentskills.io](https://agentskills.io)-style skills.
- ⚙️ **Operations tested for real:** agent lifecycle (suspend/resume/reincarnate), scheduled events, a human-in-the-loop approval gate, cost and observability reporting, and artifact delivery.
- 🔀 **Orchestration patterns measured:** pipeline, fan-out/fan-in (about 1.8× wall-time speedup) and author/reviewer.
- 🔬 **Experiment-driven:** every capability is tested in a dated experiment with hypotheses, timeline, evidence and lessons learned.
- ✅ **Engineering hygiene:** template validator, unit tests, Python and Markdown lint, link checks, and Mermaid rendering checks in GitHub Actions CI. Architecture Decision Records document the reasoning.

## Skills and topics practiced

`Generative AI` · `LLM agents` · `Agentic workflows` · `Multi-agent orchestration` ·
`Orchestrator–worker pattern` · `Agent harness engineering (Claude Code)` ·
`Prompt & context engineering` · `Agent skills` · `Model Context Protocol (MCP)` ·
`Agent-to-agent communication (A2A)` · `Human-in-the-loop` · `Agent lifecycle management` ·
`Event-driven agents` · `LLM observability (OpenTelemetry)` · `Cost tracking` · `Containerized agents (Docker)` ·
`Google Cloud` · `Evaluation & verification of agent output` · `Python` · `CI/CD`

## How it works

```mermaid
flowchart LR
    H[You] -- objective --> TL[tech-lead]
    TL -- charter, plan, briefs --> W1[software-architect]
    TL --> W2[software-engineer / game-developer / ml-engineer]
    TL --> W3[qa-engineer]
    TL --> W4[code-reviewer]
    W1 & W2 & W3 & W4 -- reports --> TL
    TL -- final report --> H
```

1. **Intake:** the lead writes a charter (goal, deliverables, acceptance criteria).
2. **Team design:** it classifies the domain (library/service, systems, game, AI/ML, research, infra), then picks 2-4 roles and a workflow pattern (pipeline, fan-out, author/reviewer, spike-first).
3. **Execution:** it writes self-contained briefs, starts agents with `scion start --type <role>`, and waits on events.
4. **Verification:** QA checks each acceptance criterion, and a reviewer reviews the code. There are at most 2 fix rounds.
5. **Delivery:** the lead integrates, runs the quality gate, writes a final report with evidence and an active-time table, and publishes it as a Scion artifact.
6. **Operations throughout:** it suspends waiting workers, sets scheduled check-ins instead of polling, and asks a human before spending, deploying or pushing.

Details: [docs/architecture.md](docs/architecture.md).

## Repository layout

```text
.
├── scion-templates/            # Scion agent templates, one per role
│   ├── tech-lead/              #   orchestrator: the only agent a human starts
│   ├── software-architect/
│   ├── software-engineer/
│   ├── game-developer/
│   ├── ml-engineer/
│   ├── qa-engineer/
│   ├── code-reviewer/
│   ├── devops-engineer/
│   ├── researcher/
│   └── technical-writer/
├── skills/                     # Canonical skills, copied into templates
│   ├── team-assembly/          #   objective → domain → roles → pattern → plan
│   ├── team-operations/        #   lifecycle, events, human-in-the-loop, cost, delivery
│   ├── handoff-protocol/       #   briefs, reports, program directory
│   ├── engineering-standards/  #   definition of done, git, testing, security
│   └── language-playbooks/     #   Python, Rust, C++, C#, game engines, AI/ML
├── experiments/                # Dated experiments with evidence and lessons
├── docs/                       # Architecture, ADRs, roadmap, Scion field notes
├── scripts/                    # Skill/template sync, validator, team report
└── tests/                      # Unit tests (validator, team report)
```

## Quick start

Requirements: a Scion project connected to a Hub, with the Claude Code harness configured.

```bash
# 1. Validate templates and skills locally
python3 scripts/validate_templates.py
python3 -m unittest discover -s tests -v

# 2. Publish the templates to your Scion Hub (project scope)
bash scripts/sync-templates.sh

# 3. Give the tech lead an objective
scion start my-lead --type tech-lead --harness claude \
  "Read your objective at /workspace/objective.md and follow your role instructions."
```

Example objectives the team is designed for:

- *"Build a Rust CLI that indexes Markdown notes with full-text search and tests."*
- *"Prototype a 2D roguelike in Godot 4 with procedural rooms and a headless test for the level generator."*
- *"Fine-tune a small text classifier on a public dataset and report metrics against a baseline."*
- *"Create a C#/.NET minimal API with CI and a Dockerfile, deployable to Cloud Run."*

## Experiments

| # | Experiment | Result |
|---|---|---|
| [001](experiments/001-scion-baseline/report.md) | **Multi-agent baseline:** an agent spawns a researcher agent, they exchange messages and files, and the coordinator verifies and consolidates | ✅ All core hypotheses confirmed. The researcher finished in about 2 min |
| [002](experiments/002-tech-team-dryrun/README.md) | **Tech-team dry run:** `tech-lead` receives an objective and autonomously staffs and runs its own team | ✅ Delivered a tested Python CLI in about 5 min with 2 workers. 54 tests pass and all acceptance criteria are met |
| [003](experiments/003-scion-operations/README.md) | **Operations:** lifecycle, scheduled events, human-in-the-loop, cost/observability, delivery | ✅ Suspend/resume keeps memory and stop/resume resets it. A scheduled event woke a suspended agent. The human approval gate was honored. Fallbacks are documented for disabled hub features |
| [004](experiments/004-orchestration-patterns/README.md) | **Orchestration patterns:** pipeline vs fan-out vs author/reviewer | ✅ Fan-out of 2 researchers took 1m11s of wall time for 2m05s of agent work (about 1.8×). Includes A2A and OpenTelemetry research briefs |

See the [roadmap](docs/roadmap.md) for upcoming experiments: MCP agent, workspace isolation,
token-level cost with OpenTelemetry, webhooks, and an A2A edge gateway.

## What I'm learning

Key takeaways so far are in [docs/scion-notes.md](docs/scion-notes.md), for example:

- File-based handoffs (briefs/reports) are more robust than long messages between agents.
- Verification must be explicit. The orchestrator re-checks worker claims against primary sources.
- Small configuration details (such as a pinned model alias) can stall an autonomous team, so every template needs a real smoke test.
- An agent's context is not durable: suspend keeps it, stop wipes it. Anything important goes into files and handoffs.
- Parallel fan-out is cheap to start, and the coordinator's verification becomes the bottleneck.

## License

[MIT](LICENSE) © Igor Comune
