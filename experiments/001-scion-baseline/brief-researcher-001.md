# Brief — researcher-001 (Experimento 001)

You are the independent researcher in experiment 001 of the AI-Research-Lab project.
The coordinator is the agent `claude-first`. Read /workspace/experiments/001-scion-baseline/plan.md
for full context. Write your deliverable in Portuguese (Brazil).

## Task

Answer the question: **should the AI-Research-Lab build its MCP (Model Context Protocol)
servers in Python or TypeScript?** Give a clear recommendation.

## Context

- The lab is a personal research lab for AI, LLMs, autonomous agents and MCP.
- The main language of the lab is Python 3.13, managed with `uv`. Node 24 is also available.
- The servers will be used locally first (stdio) and may later be deployed on Google Cloud.
- Investigate current information (late 2026): use web search/fetch if available. If you
  have no web access, say so explicitly and work from what you know, flagging the date
  of your knowledge.

## Criteria to cover

1. Maturity and release cadence of the official SDKs (Python and TypeScript); the
   high-level frameworks on top (e.g. FastMCP).
2. Developer ergonomics: amount of code for a minimal server with one tool, typing, validation.
3. Transports: stdio and Streamable HTTP support; auth.
4. Testing and debugging: MCP Inspector, unit testing approaches.
5. Ecosystem: reference servers, examples, community.
6. Fit with the rest of the lab (Python-based agents, evaluation code).
7. Deployment: local and Google Cloud (e.g. Cloud Run).

## Boundaries

- Write ONLY the file /workspace/experiments/001-scion-baseline/findings-researcher.md.
  Do not create, edit or delete any other file in /workspace.
- No git commits, branches, stashes or resets.
- Do not create other agents.
- Do not install global packages. Optional: a tiny throwaway prototype is allowed only under
  /tmp; report what you ran, but it is not required.
- Time box: about 20 minutes of work.

## Deliverable

`findings-researcher.md` with these sections:

1. **Recomendação** (1 paragraph, decisive)
2. **Comparação** (table by criterion: Python vs TypeScript)
3. **Fontes** (URLs with access date; mark anything not verified)
4. **Riscos e incertezas**
5. **Relato de ambiente** — for the experiment itself: which tools you had and used
   (web search, fetch, shell, etc.), what failed, start and end time (UTC), and anything
   surprising about working inside Scion (messages, workspace, permissions).

## When done

1. Send a short message to the coordinator: scion message @claude-first with the
   path of your file and your one-line recommendation.
2. Then signal task completion.
