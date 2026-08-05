"""Deferring work from a FastAPI request handler.

The request returns immediately; the heavy work runs in the worker.
"""
from fastapi import FastAPI, BackgroundTasks

from deferloom import Scheduler, defer

app = FastAPI()


@defer(retries=5, timeout=120)
def rebuild_search_index(dataset_id: str) -> dict:
    # ... expensive reindexing ...
    return {"dataset": dataset_id, "docs": 12345}


@app.post("/datasets/{dataset_id}/reindex")
def reindex(dataset_id: str):
    task = rebuild_search_index.delay(args=(dataset_id,))
    return {"task_id": task.id, "state": task.state}


@app.get("/tasks/{task_id}")
def task_status(task_id: int):
    from deferloom.store import get_store
    t = get_store().get(task_id)
    return {"id": t.id, "state": t.state, "attempts": t.attempts}
