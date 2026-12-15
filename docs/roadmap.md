# Roadmap

Learning path for Scion and multi-agent orchestration. Each item becomes an experiment
in [`experiments/`](../experiments) with a plan, results and lessons learned.

| # | Topic | Scion features | Status |
|---|---|---|---|
| 001 | Multi-agent baseline: agent creates agent, messaging, shared files | `start`, `message`, shared workspace | ✅ done |
| 002 | Generalist tech team: templates + skills, autonomous team assembly | `templates sync`, `--type`, message modes | ✅ done |
| 003 | MCP agent: minimal Python MCP server and an agent that consumes it | template `mcp_servers` | planned |
| 004 | Workspace isolation: branch/worktree per agent, merge by the lead | `start --branch`, workspace modes | planned |
| 005 | Orchestration patterns: pipeline vs fan-out vs author/reviewer on one task | templates from 002 | planned |
| 006 | Resilience: suspend/resume, reincarnation, handoff documents | `suspend`, `resume`, `reincarnate` | planned |
| 007 | Event-driven agents: cron schedules and GitHub webhooks | `schedule`, `trigger` | planned |
| 008 | Human-in-the-loop approvals | `decisions`, `command` | planned |
| 009 | Secrets and least privilege per agent | `secret`, `--role` | planned |
| 010 | Cost and observability: tokens per agent and per pattern | `usage` (hub usage ledger) | planned |
| 011 | Agent-to-agent protocols: A2A vs Scion messaging | A2A SDK, `message` | planned |
| 012 | Publishing results: artifacts and exposed web apps | `artifact`, `expose` | planned |
