# CodexFlow

CodexFlow is a Codex Skill for safer, more consistent software project work.

It helps Codex take over a local project like a careful development assistant: confirm the real project root, read only the memory files that matter, classify task risk, make the smallest useful change, verify real behavior, and update project memory after the work is done.

## Why

AI coding sessions often fail for practical reasons:

- The assistant starts from the wrong folder.
- It rereads too much context or misses the important files.
- It changes code before understanding project rules.
- It fixes one issue while breaking another flow.
- It finishes without recording what changed or how it was verified.

CodexFlow turns those habits into an explicit workflow.

## What It Does

- Confirms the project root, stack markers, git state, and available memory files.
- Uses task modes: `Assess`, `Init`, `Light`, `Standard`, `Deep`, `Recover`, and `Import`.
- Keeps "look first, do not write" requests read-only.
- Reads project memory selectively instead of loading every file.
- Supports root-level memory files:
  - `AGENTS.md`
  - `MEMORY_INDEX.md`
  - `NEXT_TASKS.md`
  - `PROJECT_CONTEXT.md`
  - `PROGRESS.md`
  - `DECISIONS.md`
  - `VERIFICATION.md`
- Creates checkpoints before high-risk work.
- Encourages concrete verification: tests, API probes, browser checks, database counts, or live system checks.
- Updates project memory with conclusions instead of long logs.

## Good Fit

CodexFlow is useful for:

- Local web apps
- FastAPI backends
- React/Vite frontends
- WeChat mini programs
- MySQL-backed business systems
- Internal tools
- Data import workflows
- Recovery of last-known-good behavior
- Projects that need persistent AI-readable memory

## Install

Clone or download this repository, then copy the `codexflow` skill folder into your Codex skills directory.

On Windows:

```powershell
Copy-Item -Recurse .\codexflow C:\Users\<your-user>\.codex\skills\codexflow
```

If you clone this repository directly as the skill folder, copy the repository contents into:

```text
C:\Users\<your-user>\.codex\skills\codexflow
```

Restart Codex after installing so the skill list refreshes.

## Folder Structure

```text
codexflow/
  SKILL.md
  agents/
    openai.yaml
  scripts/
    inspect_project.py
    init_project_memory.py
    append_progress.py
    make_checkpoint.py
  templates/
    AGENTS.template.md
    MEMORY_INDEX.template.md
    NEXT_TASKS.template.md
    PROJECT_CONTEXT.template.md
    PROGRESS.template.md
    DECISIONS.template.md
    VERIFICATION.template.md
```

## Scripts

Inspect a project without writing files:

```powershell
python scripts/inspect_project.py --root <project>
```

Initialize project memory files without overwriting existing files:

```powershell
python scripts/init_project_memory.py --root <project>
```

Append a compact progress entry:

```powershell
python scripts/append_progress.py --root <project> --title "Task" --mode Standard
```

Create a checkpoint before high-risk work:

```powershell
python scripts/make_checkpoint.py --root <project> --title "Risky task"
```

## Project Memory Model

CodexFlow uses a small set of root-level project memory files:

- `AGENTS.md`: project rules and hard constraints.
- `MEMORY_INDEX.md`: short map of current source of truth, priorities, and memory files.
- `NEXT_TASKS.md`: current task queue.
- `PROJECT_CONTEXT.md`: architecture, stack, startup commands, API notes, database notes, deployment notes.
- `PROGRESS.md`: compact history of completed work and known fixes.
- `DECISIONS.md`: durable decisions about stack, database, APIs, deployment, or structure.
- `VERIFICATION.md`: real commands, URLs, and checks used to prove the project works.

The goal is not to create more documentation. The goal is to keep enough project memory for Codex to work accurately across sessions.

## Task Modes

- `Assess`: read-only feasibility and inspection.
- `Init`: create project memory files.
- `Light`: isolated copy, style, UI text, or small obvious fixes.
- `Standard`: normal feature work, bug fixes, and integration tasks.
- `Deep`: database, auth, permissions, deployment, core API contracts, performance, or multi-module work.
- `Recover`: restore previous good behavior from evidence.
- `Import`: import external data into the real system with preview, duplicate checks, and verification.

## Repository Description

Suggested GitHub description:

```text
A Codex Skill for safer project takeover, selective memory reading, risk-based coding, verification, and project progress tracking.
```

## License

MIT
