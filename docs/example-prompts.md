# CodexFlow Example Prompts

Copy and adapt these prompts when you want Codex to use CodexFlow.

## Inspect Only

```text
Use CodexFlow to inspect this project. Do not modify files. Summarize the structure, key files, risks, source of truth, and recommended next steps.
```

## Safe Bug Fix

```text
Use CodexFlow to fix this bug. Read only the necessary files. Before editing, explain the cause, risk level, edit plan, and verification method.
```

## Controlled Feature Development

```text
Use CodexFlow to implement this feature. First inspect the relevant files, then create a plan and wait for approval before changing files.
```

## Progress Handoff

```text
Use CodexFlow to summarize what has been completed, what remains, which files changed, how the work was verified, and what risks still exist.
```

## Risk Review

```text
Use CodexFlow to review the risk of this change before implementation. Identify affected modules, API or database impact, rollback options, and verification steps.
```

## Verification Request

```text
Use CodexFlow to verify this change. Run the strongest practical checks available and report actual evidence, not just a code summary.
```

## Data Import

```text
Use CodexFlow for this import. Preview the data first, map fields to the existing system, check duplicates, import only after the preview is clean, and verify counts from the real system.
```

## Recovery

```text
Use CodexFlow to recover the previous good behavior. First reconstruct evidence from git history, logs, old assets, or deployment state before rewriting anything.
```
