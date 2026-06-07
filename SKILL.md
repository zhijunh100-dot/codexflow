---
name: codexflow
description: Project takeover and coding workflow for local software projects. Use when Codex is asked to inspect, initialize, modify, debug, recover, import data into, or verify a code project, especially FastAPI backends, React/Vite frontends, WeChat mini programs, MySQL-backed systems, automation tools, or any repo that has AGENTS.md, MEMORY_INDEX.md, NEXT_TASKS.md, PROJECT_CONTEXT.md, PROGRESS.md, DECISIONS.md, or VERIFICATION.md. Guides Codex to confirm the real project root, read only needed project memory, choose a risk mode, make the smallest safe change, verify real behavior, and update project memory.
---

# CodexFlow

CodexFlow is a project execution workflow. Use it to become effective inside an existing project without rereading everything, guessing the source of truth, or leaving the project memory stale.

## Core Rule

Optimize for real working software:

1. Confirm the real project root and active source of truth.
2. Read project memory selectively.
3. Classify the task mode and risk.
4. Explain the likely cause and planned files before editing.
5. Make the smallest effective change.
6. Verify with the strongest practical check.
7. Update project memory with conclusions, not long logs.

## Project Memory Files

Prefer this root-level memory system:

- `AGENTS.md`: project rules. Read when present before project work.
- `MEMORY_INDEX.md`: concise memory map and current source of truth. Read when present.
- `NEXT_TASKS.md`: priority queue. Read early when present.
- `PROJECT_CONTEXT.md`: architecture, stack, startup, module map. Read only when architecture or commands matter.
- `PROGRESS.md`: progress and known historical fixes. Read only recent relevant sections.
- `DECISIONS.md`: durable technical decisions. Read for database, API, framework, auth, deployment, or major structure changes.
- `VERIFICATION.md`: project-specific verification commands and real-user checks. Read before claiming a coding task is complete.

If a project uses older `.codexflow/` memory files, treat them as legacy input. Prefer migrating summaries into the root-level memory files only when the user asks or when initialization is explicitly requested.

## Tools

Use bundled scripts when useful:

- `scripts/inspect_project.py --root <path>`: read-only project scan for stack, git state, commands, and memory-file presence.
- `scripts/init_project_memory.py --root <path>`: create missing memory files from templates without overwriting existing files.
- `scripts/append_progress.py --root <path> --title ...`: append a compact entry to `PROGRESS.md`.
- `scripts/make_checkpoint.py --root <path> --title ...`: create `checkpoints/*.md` with git state and rollback notes.

Do not run initialization scripts unless the user asks to create project memory, or the task clearly requires initialization and the user has already approved it.

## Task Modes

Use the lightest mode that can safely solve the task.

### Assess

Use for feasibility checks, folder/package review, "look first", "do not write code", or unclear requests.

- Read-only only.
- Run safe inspection commands.
- Do not edit, install, initialize, or generate artifacts.
- Output findings, risks, and recommended next action.

### Init

Use when the user asks to initialize project memory or create the workflow files.

- Confirm the project root.
- Run `init_project_memory.py`.
- Optionally run `inspect_project.py` and summarize into the templates if the user asks for populated memory.
- Never overwrite existing memory files unless explicitly requested.

### Light

Use for copy, styles, labels, small UI feedback, simple config fixes, or isolated obvious bugs.

- Read: `AGENTS.md`, `MEMORY_INDEX.md`, `NEXT_TASKS.md` if present.
- Usually avoid `PROJECT_CONTEXT.md` unless locating commands or modules is necessary.
- Do not touch database schema, API contracts, auth, deployment, or broad shared modules.

### Standard

Use for normal bug fixes, small features, front/backend integration, normal page/API changes, import helpers, and interaction fixes.

- Read: required memory files plus `PROJECT_CONTEXT.md` and `VERIFICATION.md` when present.
- Read only relevant recent `PROGRESS.md` sections, not the whole file if it is long.
- Update `PROGRESS.md` and `NEXT_TASKS.md` after completion when project memory exists.

### Deep

Use for database changes, auth/permission/payment, deployment, core API response formats, data source changes, multi-module refactors, production recovery, performance/concurrency, or anything with high blast radius.

- Read: required memory files plus `PROJECT_CONTEXT.md`, `DECISIONS.md`, `VERIFICATION.md`, and relevant `PROGRESS.md`.
- Create a checkpoint before editing when git or project memory is available.
- Stop for user confirmation before destructive operations, schema migrations, major rewrites, or changing public API contracts.

### Recover

Use when the user wants a previous good behavior restored.

- First reconstruct evidence: git history, existing backups, deployment files, logs, hashes, or old assets.
- Do not rewrite from scratch until the old behavior cannot be recovered.
- Verify the restored behavior directly.

### Import

Use when the user asks to import spreadsheet, CSV, PDF-extracted, or scraped data into a real system.

- Treat the real app/database/API as source of truth.
- Preview and map fields before writing.
- Check duplicates and counts before and after.
- Verify through the live API/dashboard or database query, not only a transformed file.

## Pre-Work Checklist

Before editing code:

1. Confirm `cwd` and likely project root.
2. Check for `AGENTS.md`, `MEMORY_INDEX.md`, and `NEXT_TASKS.md`.
3. Read only the memory files required by the mode.
4. Inspect relevant code paths with fast tools such as `rg`.
5. State the likely cause, planned files, and verification method.

Use a short localized version of this format when the user writes Chinese:

```text
Mode:
Files read:
Reason:
Planned edits:
Risk:
Verification:
```

Keep the pre-work message short. Do not turn routine tasks into long planning documents.

## Stop Gates

Pause and ask before proceeding when the next step would:

- Delete or overwrite user data.
- Run a migration or change database schema.
- Change auth, permissions, payment, or security boundaries.
- Replace the framework, database, or deployment model.
- Modify a public API response contract.
- Touch production services without a clear rollback path.
- Write files during an Assess-only request.
- Continue after discovering the current checkout is not the real running source.

## Editing Rules

- Keep changes local to the request.
- Preserve existing stack, naming, and directory structure.
- Prefer existing helpers and patterns over new abstractions.
- Do not fix unrelated issues unless they block the task.
- Do not hard-code secrets; use `.env` or environment variables.
- For APIs, explain path, parameters, response fields, and frontend/backend field mapping when relevant.
- For frontend work, ensure usable states: loading, error, empty data, and button feedback when the changed flow needs them.
- For backend work, run startup, tests, endpoint probes, or the smallest useful verification.

## Verification

Choose concrete checks over code-only claims:

- Run project tests or targeted tests when available.
- Start the local dev server when needed.
- Use HTTP/API probes for backend changes.
- Use browser verification for frontend changes.
- Check database counts or live API results for imports.
- If verification cannot run, state exactly why and provide the next command.

Before claiming completion, compare actual command output or observed behavior against the goal.

## Memory Updates

When project memory exists and files were changed:

- Update `PROGRESS.md` with a compact entry: date, task, mode, changed files, root cause, verification, result, next notes.
- Update `NEXT_TASKS.md` if priorities changed or a follow-up remains.
- Update `DECISIONS.md` only for durable technical decisions.
- Update `MEMORY_INDEX.md` only when source of truth, priority, major module, or key known issue changed.
- Keep memory concise. Do not paste long logs, stack traces, full diffs, or temporary guesses.

Use this completion format:

```text
Result:
Changed files:
Verification:
Memory updates:
Next step:
```

## Initialization Template Set

The canonical project memory set is:

```text
AGENTS.md
MEMORY_INDEX.md
NEXT_TASKS.md
PROJECT_CONTEXT.md
PROGRESS.md
DECISIONS.md
VERIFICATION.md
checkpoints/
```

Use `templates/` as the source for initialization. Existing files are preserved by default.
