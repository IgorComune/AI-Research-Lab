# Roadmap

Learning path for Scion and multi-agent orchestration. Each item is an experiment in
[`experiments/`](../experiments) with evidence and lessons learned.

| # | Topic | Scion features | Status |
|---|---|---|---|
| 001 | Multi-agent baseline: agent creates agent, messaging, shared files | `start`, `message`, shared workspace | ✅ done |
| 002 | Generalist tech team: templates + skills, autonomous team assembly | `templates sync`, `--type`, message modes | ✅ done |
| 003 | Operations: lifecycle, scheduled events, human-in-the-loop, cost/observability, delivery | `suspend`, `resume`, `stop`, `reincarnate`, `schedule`, `artifact` | ✅ done |
| 004 | Orchestration patterns: pipeline vs fan-out vs author/reviewer | templates from 002 | ✅ done |
| 005 | MCP agent: minimal Python MCP server (`mcp` 2.x) and an agent that consumes it | template `mcp_servers` | next |
| 006 | Workspace isolation: branch/worktree per agent, merge by the lead | `start --branch`, workspace modes | planned |
| 007 | Token-level cost: Claude Code OpenTelemetry export to a collector / Langfuse | agent `env`, OTLP | planned |
| 008 | Webhook-driven agents (GitHub push → reviewer) | `trigger` *(needs the hub experiment)* | blocked by hub config |
| 009 | Formal approvals: decision cards and command requests | `--decisions`, `--command-request` *(hub experiments)* | blocked by hub config |
| 010 | A2A edge gateway: expose a Scion agent behind an Agent Card | `a2a-sdk` 1.4.x | planned |
