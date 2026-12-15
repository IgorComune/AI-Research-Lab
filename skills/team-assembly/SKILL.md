---
name: team-assembly
description: >-
  Turn a high-level technology objective (software, games, AI/ML, tooling, research)
  into a right-sized agent team: classify the domain, pick roles from the tech-team
  catalog, choose a workflow pattern, assign file ownership, and write briefs.
  Use when you are the tech-lead and must decide who to staff before starting agents.
---

# Team Assembly

A repeatable method to go from **objective → team → plan**. It follows common IT
practice: discovery, architecture, implementation, verification, release, documentation.

## 1. Frame the objective

Write `charter.md` in the program directory before staffing anyone:

| Field | Question |
|---|---|
| Goal | What outcome does the requester want, in one sentence? |
| Deliverables | Which concrete artifacts prove it is done (repo, binary, model, report)? |
| Domain | Which profile below fits best? (one primary, optional secondary) |
| Stack | Languages, engines, frameworks. If unspecified, pick the playbook default |
| Constraints | Deadline, budget (agent count), hardware (GPU?), licenses, platforms |
| Acceptance criteria | Testable statements. They become the QA checklist |
| Out of scope | What will NOT be done |

If the goal is ambiguous **and** a wrong guess would waste more than one agent-hour,
ask the requester one consolidated question. Otherwise state assumptions in the charter.

## 2. Classify the domain

| Profile | Signals | Core roles | Add when needed |
|---|---|---|---|
| **Library / CLI / backend service** | API, CLI, package, service, Python/Rust/C#/C++ | software-engineer, qa-engineer, code-reviewer | software-architect (>1 component), devops-engineer (deploy/CI), technical-writer (public API) |
| **Systems / performance** | C++, Rust, latency, memory, embedded, native | software-architect, software-engineer, qa-engineer | code-reviewer (unsafe/concurrency), researcher (unknown algorithms) |
| **Game development** | game, engine, Godot, Unity, Unreal, Bevy, gameplay, shader | game-developer, qa-engineer | software-architect (custom engine/ECS), software-engineer (tools/backend), technical-writer (design doc) |
| **AI / ML** | model, training, dataset, evaluation, RAG, LLM, agent, fine-tune | ml-engineer, researcher, qa-engineer | software-engineer (serving/API), devops-engineer (MLOps/deploy) |
| **Research / evaluation** | compare, benchmark, survey, feasibility | researcher (1-3 in parallel), technical-writer | ml-engineer or software-engineer (prototype) |
| **Infrastructure / DevOps** | CI/CD, Docker, cloud, Kubernetes, IaC | devops-engineer, code-reviewer | software-architect (multi-service) |

Mixed objectives: union the core roles of the primary profile with the *add* roles
justified by the secondary profile.

## 3. Size the team

- **Default: 2-4 workers.** Every extra agent adds coordination cost and token spend.
- One role = one agent, unless work is truly parallel (e.g., two independent services,
  three research questions). Then start the same role several times with distinct names.
- Never exceed **6 concurrent workers** without explicit approval from the requester.
- **Models:** templates do not pin a model, so agents use the harness default. Only
  pass `--model` when you know the alias is available on this account: an alias such
  as `extra-large` can map to a model that needs extra credits, and the agent then stops
  at an interactive prompt. If you do override, use a smaller model for mechanical work
  (docs, formatting, simple tests).

## 4. Choose the workflow pattern

| Pattern | Use when | Shape |
|---|---|---|
| **Pipeline** | Each phase needs the previous output | architect → engineer → qa → reviewer → writer |
| **Fan-out / fan-in** | Independent subtasks | lead splits → N workers in parallel → lead merges |
| **Author + reviewer loop** | Quality matters more than speed | engineer ⇄ code-reviewer (max 2 rounds) |
| **Spike first** | High technical uncertainty | researcher spike → go/no-go → then build |

Most software objectives use **spike (optional) → design → fan-out build → QA → review → docs**.

## 5. Assign ownership (avoid write conflicts)

Write `ownership.md`: every path in the deliverable has exactly one owner.

- If agents have **separate clones/worktrees**, each worker gets its own branch
  `team/<program>/<role>-<slug>`, and the lead integrates.
- If agents **share one checkout** (check `SCION_WORKSPACE_MODE`), do not create or
  switch branches. Give each worker disjoint directories instead. Only the lead stages and commits.

## 6. Write briefs

One file per worker at `<program-dir>/briefs/<agent-name>.md`, using the template in the
`handoff-protocol` skill. A brief must be self-contained: the worker knows nothing else.

## 7. Plan file

Finish with `plan.md`: team table (agent, role, model, owns), phase order,
dependencies, and the acceptance checklist copied from the charter.
