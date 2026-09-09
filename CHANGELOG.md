# Changelog

## [1.0.0] - 2026-09-06

- Stable task semantics: `pending -> running -> done|failed|dead`.
- `Task.result_value()` blocking API.
- Cron scheduling via `@schedule`.
- CLI: `run`, `status`, `prune`.
- asyncio support for task functions.

## [0.9.0] - 2026-08-14

- Docs site and examples.
- Retry backoff with jitter.
- Per-task queues.

## [0.5.0] - 2026-06-20

- CLI worker (`deferloom run`).
- SQLite persistence, crash-safe re-queueing.
- Thread pool for sync tasks.

## [0.1.0] - 2026-04-11

- Initial scaffold: `@defer` decorator, in-memory scheduler.
