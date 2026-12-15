---
name: engineering-standards
description: >-
  Language-agnostic software engineering standards for team agents: definition of done,
  git conventions, code quality, testing pyramid, security hygiene and documentation.
  Use whenever you write, test, review or document code as part of a team.
---

# Engineering Standards

## Definition of Done (every code change)

- [ ] Builds from a clean checkout with documented commands
- [ ] Formatter and linter pass with zero warnings, or each warning is justified in the report
- [ ] Tests exist for new behavior and pass locally; bug fixes include a regression test
- [ ] No secrets, tokens, credentials or personal data in code, logs, or fixtures
- [ ] Public interfaces are documented (docstrings / doc comments / README section)
- [ ] The change is the smallest that satisfies the brief. No unrelated refactors

## Git conventions

- Branches: `team/<program>/<role>-<slug>`, only when your workspace is a private clone or worktree.
- Commits follow **Conventional Commits**: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`, `perf:`, `ci:`.
- One logical change per commit. Imperative mood, at most 72 characters in the subject.
- Never rewrite shared history (no force-push, no rebase of others' branches).

## Code quality

- Prefer clarity over cleverness. Name things for what they mean in the domain.
- Functions do one thing. Keep modules cohesive and dependencies explicit.
- Handle errors at the boundary where you can act on them. Never swallow errors silently.
- Validate external input (files, network, user, model output).
- Pin dependency versions with a lockfile. Prefer the standard library and mature packages.

## Testing pyramid

| Level | Share | Scope |
|---|---|---|
| Unit | most | pure logic, fast (<1 s each), no network |
| Integration | some | real boundaries: files, DB, HTTP, engine scenes |
| End-to-end / smoke | few | the deliverable runs as the user would run it |

For AI/ML, add **evaluation** as a fourth level: fixed dataset, fixed seed, recorded metrics.

## Security hygiene

- Secrets come from environment variables or a secret manager. Commit a `.env.example` with names only.
- Run the ecosystem's dependency audit where available (`pip-audit`, `cargo audit`, `dotnet list package --vulnerable`, `npm audit`).
- Treat model output and downloaded content as untrusted input.

## Documentation

- README: what it is, quick start, usage example, how to test, license.
- Architecture decisions: short ADRs (context → decision → consequences).
- Changelog entries for user-visible changes.
