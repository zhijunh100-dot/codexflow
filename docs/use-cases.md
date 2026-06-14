# CodexFlow Use Cases

CodexFlow is useful when Codex needs to work inside a real project without guessing, over-reading, or editing too early.

## 1. Taking Over An Unfamiliar Project

Use CodexFlow when Codex needs to understand a new or old codebase before making changes.

Good prompt:

```text
Use CodexFlow to inspect this project first. Do not edit files yet. Summarize the structure, key modules, source of truth, risks, and recommended next steps.
```

Why it helps:

- Confirms the real project root.
- Checks project memory files.
- Finds stack markers and startup commands.
- Produces a safer starting point before edits.

## 2. Fixing A Bug Safely

Use CodexFlow when the fix should stay narrow.

Good prompt:

```text
Use CodexFlow to fix this bug. Read only the files needed to understand it. Before editing, explain the likely cause, affected files, risk level, and verification plan.
```

Why it helps:

- Avoids unrelated refactors.
- Makes Codex explain the intended edit before changing files.
- Encourages targeted tests or runtime checks.

## 3. Working On Large Repositories

Use CodexFlow when a repository is too large to read casually.

Good prompt:

```text
Use CodexFlow for this task. Start by locating the relevant module and avoid reading unrelated directories unless the evidence requires it.
```

Why it helps:

- Encourages selective search.
- Avoids loading the whole repository into context.
- Escalates only when risk or evidence requires more context.

## 4. Multi-Step Project Work

Use CodexFlow when work spans multiple sessions or multiple changes.

Good prompt:

```text
Use CodexFlow to continue this project. Read the memory index and next tasks first, then summarize the current state before editing.
```

Why it helps:

- Keeps task history concise.
- Updates progress and next tasks after completion.
- Makes future handoff easier.

## 5. Progress Handoff

Use CodexFlow when you need a clear status summary.

Good prompt:

```text
Use CodexFlow to summarize what has been completed, what remains, what files changed, what was verified, and what risks still exist.
```

Why it helps:

- Produces action-oriented handoff notes.
- Records verification evidence.
- Separates durable decisions from temporary notes.
