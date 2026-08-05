# Configuration

deferloom is configured by environment variable or argument; there is no
config file.

| Variable | Default | Meaning |
|---|---|---|
| `DEFERLOOM_DB` | `~/.deferloom/deferloom.db` | SQLite database path |

The store is created on first use. Point it at a network filesystem with
care: SQLite locking over NFS is fragile; use a local path per worker and a
shared one only on the same host.

## Retries

Each task decides its own retry count. The worker currently re-queues failed
tasks manually; automatic backoff-driven re-scheduling lands with the retry
policy refactor.
