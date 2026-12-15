---
name: team-operations
description: >-
  Run an agent team in production-like fashion: lifecycle (suspend, resume, stop,
  reincarnate with handoff), event-driven check-ins (schedules), human-in-the-loop
  approvals, cost and observability reporting, and delivery of results (artifacts, PRs).
  Use as the tech-lead while a team is running and when closing a program.
---

# Team Operations

Field-tested in this lab (see experiments 003 and 004). Hub features marked *(experiment)*
may be disabled on a given Hub. Check once, and use the fallback if they are off.

## Lifecycle

| Situation | Action | Effect (verified) |
|---|---|---|
| Worker waits on a long dependency | `scion suspend <agent>` | Container exits and the session is kept |
| Work for a suspended worker | message with `--wake`, or `scion resume <agent> "<task>"` | Same session: the worker remembers its context |
| Worker finished, keep the record | `scion stop <agent>` | A later resume starts a **fresh** session with no memory |
| Worker done and its report is saved | `scion delete <agent>` | Frees resources. Do this at program close |
| Long-running role must migrate (new template/config, context full) | write a handoff, then `scion reincarnate <agent> --handoff-file <f>` | New generation with the same identity. Print the expected sections with `scion reincarnate --handoff-template` |

**Rule:** anything a worker must remember across a stop or reincarnation goes in a file
(report, handoff), never only in its context.

## Event-driven check-ins

- Watchdog for each long task: `scion schedule create --agent <you> --in 30m --message "check <worker>"`.
  Then you sleep (blocked) instead of polling.
- Wake a suspended worker at a set time: `scion schedule create --agent <worker> --in 1h --wake --message "<task>"`.
- Recurring jobs (nightly eval, weekly dependency audit): `scion schedule create-recurring`.
- Webhooks and triggers (`scion trigger`) *(experiment)*: react to external events such as a GitHub push.
  Fallback: a recurring schedule that checks the source.

## Human in the loop

Ask the requester **before**: spending above the budget (more than 4 workers, GPU or cloud), deploying,
committing or pushing (unless already asked to), deleting data, or changing scope.

- Preferred: a decision card (`scion message --decisions`) *(experiment: web.decisions)* or a
  command approval (`--command-request`) *(experiment: hub.command_requests)*.
- Fallback (always available): a chat question with labeled options (A/B). Then signal that you are
  waiting for the user, and record the answer in `decisions.md` with its timestamp.

## Cost and observability

- Snapshot: `python3 scripts/team_report.py <prefix>` gives a Markdown table of agents with phase and
  active time. Paste it into `final-report.md`.
- Tokens and USD: `scion usage` *(experiment: usage ledger)*. Alternative: Claude Code OpenTelemetry
  export (`CLAUDE_CODE_ENABLE_TELEMETRY=1` + `OTEL_*`), tagged with the agent name, sent to one collector.
- Live debugging: `scion look <agent>` shows the agent's terminal. A stalled agent is often sitting at an
  interactive prompt.
- Track per program: number of agents, active agent-time, wall time, fix rounds, defects found by QA/review.

## Delivery

- Publish the final report as a versioned artifact: `scion artifact publish <file> --title "<program>" --key <program>`.
  Send `scion://artifact/<id>` to the requester.
- Code: branch, then PR. Wait for CI to pass. Merge only if the requester asked for it.
- GitHub release or deploy: only after explicit human approval.
- Close the program: write the final report, then delete the workers. Keep their reports in the program directory.
