# CodexFlow

CodexFlow is a Codex Skill for safer local project work. It helps Codex confirm the project root, read only the needed project memory, classify task risk, make minimal changes, verify real behavior, and update project memory.

## Install

Copy this folder to your Codex skills directory:

```text
C:\Users\<your-user>\.codex\skills\codexflow
```

Restart Codex after installing.

## What It Does

- Confirms the real project root before editing.
- Uses task modes: Assess, Init, Light, Standard, Deep, Recover, and Import.
- Reads project memory selectively instead of loading everything.
- Supports root-level memory files such as `AGENTS.md`, `MEMORY_INDEX.md`, `NEXT_TASKS.md`, `PROJECT_CONTEXT.md`, `PROGRESS.md`, `DECISIONS.md`, and `VERIFICATION.md`.
- Provides scripts for project inspection, memory initialization, progress logging, and checkpoint creation.

## Scripts

```text
python scripts/inspect_project.py --root <project>
python scripts/init_project_memory.py --root <project>
python scripts/append_progress.py --root <project> --title "Task" --mode Standard
python scripts/make_checkpoint.py --root <project> --title "Risky task"
```

## License

MIT
