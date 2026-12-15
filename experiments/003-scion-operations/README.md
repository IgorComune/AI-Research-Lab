# Experiment 003: Scion operations (lifecycle, events, human-in-the-loop, cost, delivery)

- **Date:** 2026-12-15, 22:33–22:40 UTC · **Coordinator:** `claude-first` · **Harness:** Claude Code
- **Goal:** test, as cheaply as possible, the operational features a real agent team needs.
- **Result:** lifecycle, scheduled events, the chat-based human approval gate and artifact delivery all work. Formal decision cards, command approvals, webhook triggers and the token usage ledger are **disabled hub experiments** on this Hub. Each one has a documented, tested fallback.

## 1. Lifecycle: does an agent keep its memory?

Test agent `lifecycle-demo` was asked to memorize a codeword **without writing it to any file**.

| UTC | Step | Observation |
|---|---|---|
| 22:33:11 → :16 | `scion start` | Ready in about 5 s |
| 22:33:20 | Agent messages "ready", then goes idle | |
| 22:33:29 → :30 | `scion suspend` | Container exited in about 1 s |
| 22:34:35 | Scheduled message with `--wake` fires | Hub resumes the agent automatically |
| 22:34:45 | Agent replies **"Codeword: ORION-42"** | ✅ **Suspend/resume keeps the session** |
| 22:35:05 → :09 | `scion stop`, then `scion resume` with the same question | Stopped in about 1 s, resumed in about 3 s |
| 22:35:16 | Agent replies **"I don't know the codeword"** | ✅ **Stop/resume starts a fresh session** |
| 22:36 | `scion reincarnate --dry-run` | Shows the plan (template/image/harness/model unchanged) and the handoff template sections |

**Lesson:** context is not durable. Anything an agent must know after a stop or a
reincarnation must be in a file. This happened to the coordinator itself: it was
reincarnated earlier the same day **without a handoff** and had to reconstruct its task from scratch.

## 2. Event-driven automation

- `scion schedule create --agent lifecycle-demo --in 1m --wake --message ...` fired on time
  (22:34:35) and woke a **suspended** agent. ✅
- `scion trigger` (webhooks and event rules) returned `404 route not found`: the feature is not enabled on this Hub.
  Fallback: recurring schedules (`scion schedule create-recurring`).

## 3. Human in the loop

| Mechanism | Result |
|---|---|
| Decision card (`scion message --decisions`) | ❌ `experiment_disabled: web.decisions is off` |
| Command approval (`--command-request`) | ❌ `experiment_disabled: hub.command_requests is off` |
| **Chat approval gate** (question with A/B options + "waiting for user" status) | ✅ The requester answered **"B"** (no GitHub release, push only) about 20 s later, and the coordinator followed it |

The tech-lead template now requires approval before spending above budget, deploying,
pushing, deleting data or changing scope (`team-operations` skill).

## 4. Cost and observability

- `scion usage` returns 404 because the usage ledger is disabled. **Proxy metric:** active agent-time.
- New script [`scripts/team_report.py`](../../scripts/team_report.py) builds this table from `scion list --format json`:

| Agent | Template | Phase | Activity | Created (UTC) | Last activity | Active time |
|---|---|---|---|---|---|---|
| research-a2a | researcher | running | completed | 22:33:05 | 22:34:02 | 0m56s |
| research-otel | researcher | running | completed | 22:33:06 | 22:34:16 | 1m09s |
| lifecycle-demo | default | running | idle | 22:33:11 | 22:35:17 | 2m05s |

3 agents, total active agent-time: 4m11s.

- `scion look <agent>` was the key debugging tool: it showed a stalled agent waiting at a
  model-credits prompt in experiment 002.
- The next step for token-level cost is Claude Code's built-in OpenTelemetry export. See the
  [OTel findings](../004-orchestration-patterns/findings-otel.md).

## 5. Delivery

- ✅ The whole `experiments/` folder was published as a versioned **Scion artifact**:
  `scion artifact publish experiments --entry README.md --key lab-experiments` returned
  `scion://artifact/6f5d7fdb-…` (v1). It is readable by project members on the Hub, and a
  republish under the same key adds a version.
- Code is delivered through a branch, a PR, green CI and a merge on GitHub.
- A GitHub release was **not** created, by the human's decision in section 3.

## What changed in the lab

- New skill [`team-operations`](../../skills/team-operations/SKILL.md), installed in `tech-lead`.
- `tech-lead` now reports active time, publishes an artifact, and uses approval gates.
