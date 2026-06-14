# CodexFlow Workflow

CodexFlow gives Codex a safer operating sequence for real projects.

```text
Inspect -> Select Files -> Plan -> Edit -> Verify -> Report -> Handoff
```

## Step 1: Inspect

Understand the project before making changes.

Codex should confirm:

- Current working directory
- Likely project root
- Git state
- Existing project memory files
- Stack markers such as `package.json`, `pyproject.toml`, `requirements.txt`, or framework config files

## Step 2: Select Files

Read only files that are necessary for the task.

Codex should prefer:

- `AGENTS.md`, `MEMORY_INDEX.md`, and `NEXT_TASKS.md` when present
- `PROJECT_CONTEXT.md` when architecture or startup commands matter
- `DECISIONS.md` for database, API, auth, deployment, or framework changes
- `VERIFICATION.md` before claiming completion

## Step 3: Plan

Explain the intended changes, affected files, risk level, and verification method before editing.

The plan should stay short for small tasks and become more detailed only when the risk is high.

## Step 4: Edit

Make controlled edits.

Codex should:

- Preserve the existing stack and naming style
- Avoid unrelated refactors
- Avoid changing database schema or API contracts without explicit approval
- Keep changes close to the requested behavior

## Step 5: Verify

Run the strongest practical check.

Examples:

- Unit tests
- Build commands
- API probes
- Browser checks
- Database count checks
- Import preview and post-import verification

If verification cannot run, Codex should explain exactly why and provide the next command.

## Step 6: Report

Summarize:

- What changed
- Which files changed
- What was verified
- What remains risky
- What should happen next

## Step 7: Handoff

When project memory exists, update it with concise conclusions.

Codex should update:

- `PROGRESS.md` for completed work
- `NEXT_TASKS.md` when priorities change
- `DECISIONS.md` only for durable decisions
- `MEMORY_INDEX.md` only when the project source of truth or major state changes
