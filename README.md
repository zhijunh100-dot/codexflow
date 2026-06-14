# CodexFlow

**CodexFlow is a workflow skill that helps Codex take over real projects safely.**

Codex is powerful, but in real codebases it can read too much, edit too fast, and lose track of context. CodexFlow gives Codex a structured operating flow:

```text
Inspect -> Select Files -> Plan -> Edit -> Verify -> Report -> Handoff
```

It is designed for developers who want Codex to work more like a careful engineering assistant instead of a random code generator.

## Why CodexFlow?

When using Codex on real projects, common problems include:

- Codex scans too many files without explaining why.
- Codex starts editing before understanding the project.
- Codex touches risky files without warning.
- Codex forgets previous decisions, progress, or source-of-truth notes.
- Codex reports success before verification.

CodexFlow adds a safer workflow: inspect first, read selectively, plan before editing, track risks, verify results, and produce clear handoff notes.

## What It Does

- Project takeover checklist
- Selective file reading strategy
- Risk-based task modes
- Pre-edit planning and risk notes
- Verification before completion
- Progress tracking and handoff notes
- Scripts for project inspection, memory initialization, progress logging, and checkpoints

## When To Use It

Use CodexFlow when you want Codex to:

- Take over an existing project
- Inspect a codebase before editing
- Fix bugs without touching unrelated files
- Make controlled changes in a large repository
- Work across multiple sessions without losing project context
- Review risk before changing database, auth, deployment, or API contracts
- Import data into a real system with preview and verification

## Installation

Clone this repository directly into your Codex skills directory.

On Windows:

```powershell
git clone https://github.com/zhijunh100-dot/codexflow.git C:\Users\<your-user>\.codex\skills\codexflow
```

Or download the ZIP from GitHub, extract it, and copy the extracted folder to:

```text
C:\Users\<your-user>\.codex\skills\codexflow
```

Restart Codex after installing so the skill list refreshes.

## How To Use

Mention CodexFlow when you want a safer project workflow:

```text
Use CodexFlow to inspect this project first. Do not edit files yet.
```

For coding tasks, CodexFlow makes Codex choose the lightest safe mode:

- `Assess`: read-only feasibility and inspection
- `Init`: create project memory files
- `Light`: small isolated fixes
- `Standard`: normal bug fixes and feature work
- `Deep`: database, auth, deployment, API contracts, or multi-module changes
- `Recover`: restore previous good behavior from evidence
- `Import`: import data into a real system with checks

## Example Prompts

### Project takeover

```text
Use CodexFlow to inspect this project first. Do not edit files yet. Identify the structure, key modules, risks, and recommended next steps.
```

### Safe bug fix

```text
Use CodexFlow. Read only the files needed to understand this bug. Before editing, explain the likely cause, affected files, risk level, and verification plan.
```

### Controlled feature development

```text
Use CodexFlow to plan this feature. First inspect the relevant files, then propose an implementation plan. Wait for approval before editing.
```

### Progress handoff

```text
Use CodexFlow to summarize what has been completed, what remains, which files changed, and what risks still exist.
```

More prompts are available in [docs/example-prompts.md](docs/example-prompts.md).

## Before vs After

Without CodexFlow:

- Codex may scan too much.
- Codex may edit too early.
- Codex may forget project context.
- Codex may skip verification.
- Codex may leave no useful handoff notes.

With CodexFlow:

- Codex inspects first.
- Codex reads selectively.
- Codex plans before editing.
- Codex tracks risk.
- Codex verifies results.
- Codex records concise progress.

## Workflow

```text
User Request
     |
     v
Inspect Project
     |
     v
Select Necessary Files
     |
     v
Plan and Classify Risk
     |
     v
Controlled Editing
     |
     v
Verification
     |
     v
Progress Report and Handoff
```

See [docs/workflow.md](docs/workflow.md) for details.

## Project Memory Model

CodexFlow uses a small set of root-level project memory files:

- `AGENTS.md`: project rules and hard constraints
- `MEMORY_INDEX.md`: short map of source of truth, priorities, and memory files
- `NEXT_TASKS.md`: current task queue
- `PROJECT_CONTEXT.md`: architecture, stack, startup commands, API notes, database notes, deployment notes
- `PROGRESS.md`: compact history of completed work and known fixes
- `DECISIONS.md`: durable decisions about stack, database, APIs, deployment, or structure
- `VERIFICATION.md`: real commands, URLs, and checks used to prove the project works

The goal is not to create more documentation. The goal is to keep enough project memory for Codex to work accurately across sessions.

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

## Recommended For

- Developers using Codex daily
- AI-assisted coding workflows
- Large or legacy codebases
- Project takeover tasks
- Safer agent-based development
- Teams that need clearer AI handoff notes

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

## License

MIT
