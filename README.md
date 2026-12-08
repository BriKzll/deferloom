# deferloom

Deferred job execution for Python: decorate a function, run it later, survive restarts.

`deferloom` lets you mark any function as a background task with a decorator,
persist it to SQLite so nothing is lost on restart, and run it with a small
worker process (or in-process with asyncio). No broker, no Redis, no external
services — one dependency-free package.

```bash
pip install deferloom
```

```python
from deferloom import defer, schedule

@defer(retries=5, timeout=30)
def send_report(user_id: int):
    report = build_report(user_id)
    mail(report)

@schedule(cron="0 7 * * *")
def nightly_metrics():
    collect()

# fire and forget
send_report.delay(user_id=42)

# or grab the result when you need it
handle = send_report.delay(user_id=7)
print(handle.result(timeout=60))
```

## Features

- **Decorator API** — `@defer` turns any sync or async function into a task.
- **Durable by default** — tasks are written to SQLite before they run; a
  worker restart re-queues anything that was in flight.
- **Retries with exponential backoff + jitter**, configurable per task.
- **Cron scheduling** — `@schedule(cron="0 7 * * *")` for recurring work.
- **Async native** — async tasks run on the event loop; sync tasks run in a
  thread pool so they never block it.
- **CLI** — `deferloom run`, `deferloom status`, `deferloom prune` for
  operating a dedicated worker.
- **Zero dependencies** — stdlib only (sqlite3, asyncio, argparse).

## How it works

1. `@defer` registers the function and returns a wrapper. Calling
   `fn.delay(...)` serializes the arguments and inserts a task row into the
   store (SQLite by default, `~/.deferloom/deferloom.db`).
2. A worker — either `deferloom run` as a separate process or the in-process
   `Scheduler` — polls for due tasks, locks them, executes them, and records
   the outcome.
3. Failed tasks are retried according to their backoff policy until they
   exhaust their attempts, then marked `dead`.

## Documentation

- [Usage guide](docs/usage.md)
- [Configuration](docs/configuration.md)
- [Examples](examples/)

## Development

```bash
git clone https://github.com/DreyFTWGlitch/deferloom
cd deferloom
pip install -e ".[dev]"
pytest
```

## License

MIT

[![CI](https://github.com/DreyFTWGlitch/deferloom/actions/workflows/ci.yml/badge.svg)](https://github.com/DreyFTWGlitch/deferloom/actions/workflows/ci.yml) [![PyPI](https://img.shields.io/pypi/v/deferloom)](https://pypi.org/project/deferloom/) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
