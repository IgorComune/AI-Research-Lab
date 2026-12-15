---
name: language-playbooks
description: >-
  Default toolchains, project layouts and quality commands for Python, Rust, C++, C#,
  game engines (Godot, Unity, Unreal, Bevy) and AI/ML projects. Use when starting,
  building, testing or reviewing a project in one of these stacks and the brief does
  not specify the tooling.
---

# Language Playbooks

Use these defaults unless the brief or the existing repository says otherwise.
**An existing project's conventions always win.** If a tool is missing in the
container, note it in your report and use the closest available alternative.

## Python

- Tooling: `uv` (env + lockfile), `ruff` (lint + format), `pytest`, `mypy` or `pyright`.
  Fallback without uv: `python3 -m venv .venv && .venv/bin/pip install -e .[dev]`.
- Layout: `pyproject.toml`, `src/<pkg>/`, `tests/`.
- Quality gate: `ruff format --check . && ruff check . && mypy src && pytest -q`.
- Typing: type hints on public functions. Use `dataclasses` or `pydantic` for data.

## Rust

- Tooling: `cargo`, `rustfmt`, `clippy`, `cargo test`, `cargo audit` (optional).
- Layout: workspace `Cargo.toml` + `crates/<name>/` for multi-crate projects.
- Quality gate: `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test`.
- `unsafe` blocks need a `// SAFETY:` comment and reviewer sign-off. Errors use `thiserror` (libs) or `anyhow` (bins).

## C++

- Tooling: CMake (≥3.25) + Ninja, C++20, `clang-format`, `clang-tidy`, GoogleTest or Catch2, vcpkg or Conan for dependencies.
- Layout: `CMakeLists.txt`, `include/<proj>/`, `src/`, `tests/`, `CMakePresets.json`.
- Quality gate: `cmake --preset dev && cmake --build --preset dev && ctest --preset dev`.
- Run tests once with sanitizers (`-fsanitize=address,undefined`). Use RAII and no naked `new`/`delete`.

## C# / .NET

- Tooling: .NET SDK (current LTS), `dotnet format`, xUnit or NUnit, nullable reference types enabled.
- Layout: `<Solution>.sln`, `src/<Project>/`, `tests/<Project>.Tests/`, `Directory.Build.props` with `TreatWarningsAsErrors`.
- Quality gate: `dotnet format --verify-no-changes && dotnet build -warnaserror && dotnet test`.

## Game development

| Engine | Language | Headless test path | Notes |
|---|---|---|---|
| Godot 4 | GDScript / C# | `godot --headless` + GUT or gdUnit4 | Good default for 2D/indie. Text scenes diff well in git |
| Unity | C# | `-batchmode -runTests` (Unity Test Framework) | Needs a license on the agent. Use Git LFS for assets |
| Unreal 5 | C++ / Blueprints | Automation tests via `UnrealEditor-Cmd` | Heavy. Confirm hardware before staffing |
| Bevy | Rust | `cargo test` (ECS systems are testable as plain functions) | Code-first and CI-friendly |

- Separate **game logic** (testable, engine-agnostic where possible) from **presentation**.
- Keep a short Game Design Document (`docs/gdd.md`) with core loop, controls, win/lose conditions.
- Assets: only original or properly licensed assets. Record the license in `assets/LICENSES.md`.
- Performance budget: state the target FPS and platform in the charter.

## AI / ML

- Tooling: Python playbook + PyTorch or JAX, Hugging Face (`transformers`, `datasets`), experiment tracking (MLflow / Weights & Biases / plain JSON logs).
- Layout: `configs/`, `data/` (git-ignored, with a download script), `src/`, `notebooks/` (exploration only), `eval/`, `models/` (git-ignored).
- Reproducibility: fixed seeds, pinned versions, config files in place of hard-coded values, dataset version or hash recorded.
- LLM / agent work: version prompts as files, build an eval set before optimizing, log model ID + parameters for each run, and track cost (tokens) per run.
- Serving: FastAPI or MCP server (Python `mcp` SDK). Add a smoke test that calls the endpoint.
- No GPU available? Use small models, CPU-friendly quantization, or hosted APIs. Say which one in the report.
