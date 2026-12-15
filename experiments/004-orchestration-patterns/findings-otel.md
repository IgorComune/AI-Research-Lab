# Findings: observability for LLM agents (OpenTelemetry GenAI)

## Summary

OpenTelemetry's GenAI semantic conventions now live in their own repo (`open-telemetry/semantic-conventions-genai`, first release v0.1.0 on 2026-11-21).
They are still **Development** (not stable), but they already define spans for inference, `invoke_agent`, `invoke_workflow`, `create_agent` and `execute_tool`, plus token and latency metrics.
**Cost is not part of the conventions.** Backends work it out from token counts, and Claude Code emits its own `claude_code.cost.usage` metric.
Langfuse, Arize Phoenix and OpenLLMetry are the main open-source options, and all three take in OTel/OTLP.

## Key facts

- **Where the spec lives and its status.** The opentelemetry.io GenAI page now points to the new repo. The README, spans and agent-spans docs all say `Status: Development`. The latest core semconv is v1.46.0 (2026-12-14), but GenAI has its own version, v0.1.0. Verified:
  https://github.com/open-telemetry/semantic-conventions-genai, https://opentelemetry.io/docs/specs/semconv/gen-ai/
- **Coverage.** The spec has client inference, embeddings, retrieval, agent spans, execute-tool, events, metrics and realtime. It also has docs for MCP and A2A, and provider docs for OpenAI, Anthropic, AWS Bedrock and Azure AI Inference. Verified (docs/gen-ai listing via the GitHub API).
- **Agent attributes** (verified, from gen-ai-agent-spans.md):
  - Operations: `invoke_agent`, `invoke_workflow`, `create_agent`
  - Attributes: `gen_ai.agent.{id,name,description,version}`, `gen_ai.conversation.id`
- **Token attributes** (verified):
  - `gen_ai.usage.input_tokens` and `output_tokens`
  - Cache counts: `cache_read.input_tokens` and `cache_write.input_tokens`
  - Reasoning: `reasoning.output_tokens`
- **Tool attributes** (verified): `gen_ai.tool.{name,type,description}` and `gen_ai.tool.call.{id,arguments,result}`. Arguments and results are sensitive content and should be opt-in.
- **Metrics** (verified):
  - Latency: `gen_ai.client.operation.duration`, `gen_ai.server.time_to_first_token`, `gen_ai.server.time_per_output_token`
  - Agent-level: `gen_ai.invoke_agent.duration`, `.tool_calls`, `.inference_calls`
  - Tokens: the `gen_ai.client.inference.usage.*` token metrics
- **No cost attribute or metric** in the GenAI metrics docs. A grep for "cost" found nothing. Verified within the limits of that grep.
- **Claude Code's own telemetry.** `CLAUDE_CODE_ENABLE_TELEMETRY=1` plus the standard `OTEL_*` exporter variables. It sends:
  - Metrics: `claude_code.cost.usage` (USD), `claude_code.token.usage`, `claude_code.active_time.total`
  - Events: `claude_code.api_request`, `claude_code.tool_result`, `claude_code.tool_decision`
  - These use Claude Code's own names, not the `gen_ai.*` names.
  - Verified: https://code.claude.com/docs/en/monitoring-usage
- **Signals that matter for multi-agent setups** (opinion):
  1. One trace across agent hops. This means passing on trace context, or at least a shared `gen_ai.conversation.id`.
  2. Tokens and cost per agent and per role.
  3. Latency per step and time to first token.
  4. Tool calls and their error rate.
  5. Number of inference calls per agent invocation, which catches loops and runaway agents.
  6. Retries and stalls.
- **Open-source tools** (GitHub API data, accessed 2026-12-15):

| Tool | Stars | License | Role | OTel |
|---|---|---|---|---|
| Langfuse | ~38.7k | MIT core, `ee/` dirs under a separate license | Self-hostable tracing, cost, evals, prompts | Accepts OTLP (unverified this session) |
| Arize Phoenix | ~12.7k | Elastic License 2.0 (not OSI open source) | Tracing and evals UI | Built on OTel / OpenInference (unverified) |
| OpenLLMetry (Traceloop) | ~7.6k | Apache-2.0 | Instrumentation SDK that emits OTel spans to any backend | Native OTel (repo verified) |

## Implications for the lab

- **Do now, at almost no cost:** turn on Claude Code's built-in OTel export (`CLAUDE_CODE_ENABLE_TELEMETRY=1`, OTLP) in each Scion agent. Send it to one local collector. Tag each agent with `OTEL_RESOURCE_ATTRIBUTES` (agent name, role, experiment id). That gives cost and tokens per agent without writing any code.
- **For cross-agent traces:** Scion messages do not carry trace context (unverified, not checked). For now, use one shared id per experiment or program, mapped to `gen_ai.conversation.id`. Use `invoke_agent` / `execute_tool` names in any custom spans. Expect renames: the spec is Development and v0.1.
- **Backend choice:** Langfuse self-hosted is the most complete option with an MIT core. If we want a plain OTel stack instead, use an OTel Collector with Prometheus/Grafana for metrics and Jaeger/Tempo for spans. Avoid Phoenix if license purity matters (ELv2).

## Environment notes

- Tools: `curl` against the GitHub REST API and raw.githubusercontent.com (repo metadata, LICENSE files, the GenAI docs Markdown read with grep), and WebFetch for opentelemetry.io and the Claude Code monitoring docs.
- What didn't work: the opentelemetry.io GenAI page is now only a redirect notice. The Claude Code docs page was too long, so only the first 100k characters were read.
- Not verified: whether Langfuse and Phoenix ingest OTLP, any opt-in variable for the latest experimental conventions, and whether Scion propagates trace context.
- Start 2026-12-15T22:33:13Z; end about 2026-12-15T22:34Z. That end time is the container clock reading taken just before writing, and it looks too short for the work done, so treat the clock as unreliable.
