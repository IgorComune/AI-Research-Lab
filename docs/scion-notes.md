# Scion field notes

Practical observations from running agents in this lab (Scion `v0.4.0-preview.6`, hosted
broker, Docker runtime). These are notes from experiments, not official documentation.

## Workspace and filesystem

- With the **shared workspace** mode, every agent mounts the same `/workspace`. A file one
  agent writes is visible to the others right away. There is no git isolation: two agents
  must never switch branches or stage in the same checkout at the same time.
- `/tmp` is **private** to each container. Use a shared volume or the workspace to hand over files.
- `/workspace/.scion` is mounted **read-only** inside agents. To author templates from an
  agent, keep them elsewhere in the repo and sync them by path:
  `scion templates sync ./scion-templates/<name> --name <name>`.

## Agents and templates

- `scion start <name> --type <template> --harness claude "<short task>"` became ready in about
  5 seconds. Long briefs go in a file, and the task only points to it.
- Child agents created by an agent run fully autonomously: no human step is needed.
- Templates inherit the built-in `default` template. Only `scion-agent.yaml` and
  `agents.md` are required.
- **Do not pin `model:` aliases blindly.** `extra-large` mapped to a model that required extra
  credits, and the agent stalled on an interactive prompt (see ADR 0003).

## Messaging

- `scion message @agent` is delivered within seconds. State-change events (for example,
  COMPLETED) reach the creator automatically.
- Message modes control who may talk to whom: `none`, `owner`, `direct`, `tree`,
  `project` (default) and `hub`.
- Scion messaging is hub-centric and proprietary. It is not A2A or MCP. MCP connects agents
  to tools, and A2A is an open agent-to-agent protocol (roadmap item 011).

## Observability

- `scion look <agent>` shows the agent's terminal. It is the fastest way to debug a stalled agent.
- `scion usage` needs the hub's usage ledger experiment enabled. Without it, cost is only
  measurable as wall-clock time.
