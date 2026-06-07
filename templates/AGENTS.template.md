# Project Agent Rules

Use Chinese for user-facing summaries when the user writes Chinese. Keep code, identifiers, API paths, database fields, and commands in English.

## Working Rules

1. Confirm the real project root before editing.
2. Read `AGENTS.md`, `MEMORY_INDEX.md`, and `NEXT_TASKS.md` first when they exist.
3. Read `PROJECT_CONTEXT.md`, `PROGRESS.md`, `DECISIONS.md`, and `VERIFICATION.md` only when the task needs them.
4. Do not perform broad refactors before locating the problem.
5. Keep changes minimal and consistent with the existing stack and naming style.
6. Do not change framework, database, directory structure, or API response contracts unless explicitly requested.
7. Use MySQL by default for database work unless this project clearly uses another database or the user asks otherwise.
8. Do not hard-code secrets, accounts, database passwords, or API keys. Use `.env` or environment variables.
9. Before editing, briefly state the likely cause, planned files, and verification method.
10. After editing, run the strongest practical verification and summarize the result.
11. Update `PROGRESS.md` and `NEXT_TASKS.md` after completed code work.
12. Update `DECISIONS.md` only for durable technical decisions.
13. Update `MEMORY_INDEX.md` only when source of truth, priority, major known issue, or project state changes.

## Stop Before Proceeding

Ask before deleting data, running migrations, changing auth/permissions/payment, replacing the stack, changing public API contracts, or touching production without a rollback path.
