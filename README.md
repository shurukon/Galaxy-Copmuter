# Galaxy Computer

```
    ·  ✦  ·     ·  ✦  ·     ·  ✦  ·
         GALAXY COMPUTER
    ✦ ─────────── v1.0.0 ─────────── ✦
      the mind that remembers everything
```

An open-source local-first AI agent operating system with a 5-tier persistent
memory, 12 specialist core agents, and 1,584 trusted skills — that runs end to
end without an API key thanks to the built-in **Galaxy Echo** provider.

## What is Galaxy Computer?

Galaxy Computer is a CLI-resident, multi-agent runtime that turns plain-English
goals into coordinated work across 12 specialist agents (Code, Research, Write,
Planning, Review, Design, Data, Browser, DevOps, File, API, Security). Every
artifact, decision, and failure is written to a 5-tier memory (Working →
Episodic → Semantic → Procedural → Meta) so the next session picks up where
the last one left off. A self-hosted, in-process LLM stub called **Galaxy
Echo** lets the whole stack run offline with no provider key, so you can try
every feature before you wire up OpenAI, Anthropic, or any OpenAI-compatible
endpoint.

## Why?

- **Local-first by default.** Your code, prompts, memory vault, and audit log
  stay on your machine. No data leaves `~/.galaxy/` unless you explicitly add
  a remote provider.
- **Deep, auditable security.** Every tool call passes through a capability
  gate, the audit log is append-only, and the Windows sandbox is described in
  `docs/WINDOWS_SANDBOX.md`. OAuth2 flows are not implemented — only
  pre-obtained tokens are accepted.
- **Massive knowledge base.** 1,584 skills sourced from 18 upstream projects
  (verified per-source for license compatibility, see `SOURCES.md`) ship with
  the install, and a quarantine flow handles anything community-submitted.

## Installation

```bash
pip install -e .
python -m playwright install chromium
```

System tools used at runtime (install only what you need):

- `ffmpeg` — for the `media_*` connectors
- `tesseract` — for the `image_ocr` tool

Optional extras:

```bash
pip install -e .[composio]   # Composio connector
pip install -e .[telegram]   # Telegram channel
pip install -e .[tree-sitter] # deeper code parsing
pip install -e .[dev]        # pytest, pytest-asyncio, pytest-cov
```

## Quickstart (5 minutes)

```bash
galaxy                  # launches the REPL
galaxy> /setup          # 6-step onboarding wizard
galaxy> /goal "write a python function to read a csv file"
```

For a hands-free, scripted run of the exact same flow (great for demos and
CI), use the walkthrough:

```bash
python walkthrough.py
```

It drives `/setup` with sample inputs, runs the CSV goal, then prints
`/memory` and `/version` so you can see what was learned and what version you
are on.

## Architecture Overview

| Module        | Role                                                                 |
| ------------- | -------------------------------------------------------------------- |
| `core/`       | Orchestrator, base agent, task graph, and the 5-tier memory system.  |
| `cli/`        | The interactive REPL, slash-command dispatch, and onboarding wizard. |
| `providers/`  | Pluggable LLM clients (OpenAI-compatible, Anthropic, **Echo**).     |
| `connectors/` | 80+ tools grouped by domain: browser, files, shell, git, data, etc.  |
| `schema/`     | SQLite migrations; `storage/` is the local persistence layer.        |
| `security/`   | Capability gate, keyring-backed secrets, audit log.                 |
| `channels/`   | Remote surfaces (Telegram polling; no WebSocket bridge).             |
| `skill/`      | Skill loader, confidence lifecycle, trusted-sources allowlist.       |
| `eval/`, `observability/`, `failure/`, `concurrency/`, `context/`, `resources/`, `data/` | Cross-cutting subsystems wired into the orchestrator. |

For deep dives see `docs/SECURITY.md`, `docs/MCP_CLIENT_REWRITE.md`, and
`docs/THIRDPARTY_CONNECTORS_BATCH1.md`.

## The 12 Core Agents

| Agent        | Role                                                             |
| ------------ | ---------------------------------------------------------------- |
| Code         | Writes, edits, and runs code; produces file artifacts.           |
| Research     | Gathers information from the web and the local knowledge base.   |
| Write        | Produces long-form prose, docs, and marketing copy.              |
| Planning     | Decomposes goals into ordered sub-tasks for the orchestrator.    |
| Review       | Critiques prior agent output before it is committed to memory.   |
| Design       | Generates UI/UX artifacts and visual design notes.               |
| Data         | Queries structured data (SQL, DuckDB, ClickHouse, pandas).       |
| Browser      | Drives a real Chromium via Playwright.                           |
| DevOps       | Git, Docker, and CI workflows.                                   |
| File         | Read/write/move files inside the capability-gated workspace.     |
| API          | Calls HTTP APIs and GraphQL endpoints.                           |
| Security     | Audits changes, manages secrets, enforces the capability gate.   |

You can attach custom **Moon** agents (specialists spawned on demand by a
Core agent) through the `/agent` wizard.

## The 5 Memory Tiers

- **L1 Working** — Planets + Moons. The live scratchpad of the current goal.
- **L2 Episodic** — Asteroids. Time-stamped events with a 7-day minimum
  retention; promoted or discarded by the Subconscious Loop.
- **L3 Semantic** — Stars. Distilled, high-confidence knowledge that survives
  across sessions (gravity score ≥ 0.85).
- **L4 Procedural** — Skills. Reusable how-to bundles loaded into the
  context budget on demand.
- **L5 Meta** — Dark matter. Self-model, calibration, and cross-agent
  statistics.

Use `/memory` to inspect every tier at once.

## Key Slash Commands

| Command         | What it does                                                |
| --------------- | ----------------------------------------------------------- |
| `/goal`         | Start a new goal directly or via the guided wizard.        |
| `/setup`        | First-run onboarding (language, provider, identity).        |
| `/memory`       | Overview of all 5 memory tiers and recent activity.         |
| `/agents`       | List and manage Core + Moon agents.                         |
| `/skills`       | Browse, pin, and quarantine skills.                         |
| `/providers`    | Add or switch LLM providers; configure per-agent models.    |
| `/audit`        | Inspect the append-only audit log.                          |
| `/eval`         | Run the v1 smoke-test suite.                                |
| `/migrate`      | Apply pending SQLite schema migrations.                    |
| `/version`      | Show Galaxy version and current schema version.             |
| `/export`       | Snapshot the full Galaxy state to a portable archive.       |
| `/import`       | Restore from a previous export.                             |
| `/forget-all`   | Wipe memory (double confirmation required).                 |

Run `/help <command>` for the full argument reference.

## Documentation

- [`docs/SECURITY.md`](docs/SECURITY.md) — Capability gate, audit log,
  threat model.
- [`docs/PRIVACY.md`](docs/PRIVACY.md) — What stays local, what is sent to
  remote providers, and how to disable telemetry.
- [`docs/SKILLS_EXPANSION.md`](docs/SKILLS_EXPANSION.md) — Per-source
  license verification for the 18 trusted skill sources.
- [`docs/MCP_CLIENT_REWRITE.md`](docs/MCP_CLIENT_REWRITE.md) — Design and
  implementation of the in-process MCP client.
- [`docs/WINDOWS_SANDBOX.md`](docs/WINDOWS_SANDBOX.md) — Windows-specific
  process isolation story.
- [`docs/THIRDPARTY_CONNECTORS_BATCH1.md`](docs/THIRDPARTY_CONNECTORS_BATCH1.md) —
  Third-party connector audit (Composio, etc.).
- [`SOURCES.md`](SOURCES.md) — Full per-source attribution and license
  details for the bundled skills.

## Acknowledgments

Galaxy Computer is built on the work of 18 open-source projects, including
(but not limited to) Everything Claude Code, Anthropic's official skills,
Open Design, Browserbase, DuckDB, ClickHouse, Apollo GraphQL, Auth0, Sentry,
Brave Search, UnitOne Security, BagelHole DevOps Security, Alireza Rezvani's
Claude Skills, Google Workspace CLI, Corey Haines Marketing Skills, and
UI UX Pro Max. Each source was verified directly against its upstream
LICENSE; see `SOURCES.md` for the full list, deliberate exclusions, and
licensing rationale.

## License

MIT © 2026 Galaxy Computer
