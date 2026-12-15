# Findings: Agent2Agent (A2A) protocol

## Summary

A2A is an open protocol that lets independent AI agents find each other, delegate tasks and exchange results across vendors. The current spec is **v1.0.1** (GitHub release 2026-05-28; v1.0.0 shipped 2026-03-12 with many breaking changes from v0.3). The Linux Foundation hosts it (Google contributed it), and a 9-company TSC governs it. The official Python SDK is `a2a-sdk` **1.4.1** (PyPI, 2026-12-08). It implements spec 1.0, with a compatibility mode for 0.3. A2A and MCP are complements: MCP connects an agent to tools and context, and A2A connects agents to other agents. Scion is a hub-based orchestrator. It owns agent lifecycle, workspaces and messaging inside one trust domain. A2A is point-to-point HTTP between independently run agents and has no lifecycle management.

## Key facts

| Topic | Fact | Source | Status |
|---|---|---|---|
| Spec version | Latest release v1.0.1 (2026-05-28); v1.0.0 2026-03-12; previous line v0.3.0 | https://api.github.com/repos/a2aproject/A2A/releases/latest ; https://github.com/a2aproject/A2A/blob/main/CHANGELOG.md | verified |
| Normative source | `specification/a2a.proto` (protobuf) plus a generated JSON schema dir; enums follow ProtoJSON (ADR-001) | https://github.com/a2aproject/A2A/tree/main/specification | verified |
| Governance | Linux Foundation project, Apache-2.0. TSC seats: Google, Microsoft, Cisco, AWS, Salesforce, ServiceNow, SAP, IBM, Bloomberg | https://github.com/a2aproject/A2A/blob/main/GOVERNANCE.md | verified |
| Bindings | JSON-RPC 2.0 over HTTP(S), gRPC, and an HTTP/REST binding (`application/a2a+json`) | README + CHANGELOG 1.0.1 + a2a-python README | verified (REST details unverified) |
| Python SDK | `a2a-sdk` 1.4.1, async, supports gRPC and HTTP transports for client and server; repo a2aproject/a2a-python | https://pypi.org/pypi/a2a-sdk/json ; https://github.com/a2aproject/a2a-python | verified |
| Other SDKs | Official repos for Java, JS/TS, .NET, Go, Rust (`a2a-rs`), plus a TCK, inspector, CLI and gateway | https://api.github.com/orgs/a2aproject/repos | verified (maturity of each unverified) |
| Agent Card | JSON metadata that describes an agent's identity, skills, endpoint/transports, auth schemes and capabilities (streaming, push, extended card). Clients usually fetch it from `/.well-known/agent-card.json`. An authenticated extended card is available via `GetExtendedAgentCard` | README ; a2a.proto | verified (well-known path from docs/memory, unverified here) |
| Tasks | Stateful unit of work. States: SUBMITTED, WORKING, INPUT_REQUIRED, AUTH_REQUIRED, COMPLETED, FAILED, CANCELED, REJECTED. RPCs: SendMessage, GetTask, ListTasks, CancelTask | a2a.proto | verified |
| Messages/artifacts | Messages carry Parts (text, file, structured data). Task outputs are Artifacts | a2a.proto / docs | verified at concept level |
| Streaming & async | `SendStreamingMessage` and `SubscribeToTask` stream status and artifact updates (SSE over HTTP, server stream over gRPC). Long jobs use webhook push notifications (`*TaskPushNotificationConfig` RPCs) | a2a.proto ; README | verified |
| MCP | Separate LF-hosted protocol for agent-to-tool/context. Latest spec tag 2026-07-28 | https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases/latest | verified (tag only) |

### Comparison

| Aspect | A2A | MCP | Scion (hub messaging) |
|---|---|---|---|
| Purpose | Agent ↔ agent delegation | Agent ↔ tools/data | Orchestrate and coordinate agents you run |
| Topology | Peer-to-peer HTTP/gRPC, discovery via Agent Card | Client ↔ server (stdio/HTTP) | Central hub, CLI, mailbox-style messages |
| Unit of work | Task with lifecycle states + artifacts | Tool call / resource read | Brief/report files + free-text messages + status signals |
| Opacity | Remote agent is a black box | Tools are transparent functions | Agents share workspaces/volumes and are inspectable |
| Lifecycle mgmt | None (you host agents yourself) | None | Start, suspend, resume, workspaces |
| Auth | OAuth2/OIDC/API key declared in the card | OAuth 2.1 for HTTP | Hub identity, single trust domain |

## Implications for the lab

- **No need to adopt it inside Scion now.** Scion already covers what A2A does within one lab: discovery, messaging and status. It also does lifecycle and workspaces, which A2A doesn't cover. Adding A2A internally would mean running an HTTP server per agent, with little gain.
- **Copy its task model.** The A2A task states (submitted/working/input-required/completed/failed/canceled/rejected) and the "artifact" output map closely onto our `sciontool status` signals and report files. Aligning our handoff vocabulary with these states costs little, and it would make a future bridge easy.
- **Use A2A at the edge, if at all.** If the lab needs to call or expose agents outside Scion (another vendor's agents, ADK/LangGraph agents), a thin gateway that wraps a Scion agent behind an Agent Card with `a2a-sdk` 1.4.x is the sensible pilot. Pin to spec 1.0, because 0.3 → 1.0 broke compatibility.

## Environment notes

- Start 2026-12-15T22:33:14Z, end 2026-12-15T22:34Z (UTC). Within the 5-minute time box.
- Tools: `curl` against the GitHub REST API (releases, org repos, contents), raw.githubusercontent.com (README, GOVERNANCE, CHANGELOG, a2a.proto), PyPI JSON API, and `python3 -I` for parsing.
- Failures: the first loop failed because of zsh glob expansion on an unquoted `?` URL (fixed by quoting), and one redirect to `$TMPDIR` failed because the variable is unset (used the scratchpad instead). I didn't fetch a2a-protocol.org docs pages, so Agent Card path and REST binding details are unverified. I wrote no prototype because of the 5-minute time box.
