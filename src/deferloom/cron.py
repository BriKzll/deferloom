"""Minimal cron expression support: minute hour dom month dow.

next_after walks minute-by-minute; schedules coarser than a minute are
exact, finer ones snap to the minute boundary.
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Callable, Optional


@dataclass(frozen=True)
class Cron:
    minute: str = "*"
    hour: str = "*"
    dom: str = "*"
    month: str = "*"
    dow: str = "*"

    @classmethod
    def parse(cls, expr: str) -> "Cron":
        parts = expr.split()
        if len(parts) != 5:
            raise ValueError(f"cron expression needs 5 fields, got {len(parts)}: {expr!r}")
        return cls(*parts)

    def matches(self, t: time.struct_time) -> bool:
        return all((
            _field(self.minute, t.tm_min, 0, 59),
            _field(self.hour, t.tm_hour, 0, 23),
            _field(self.dom, t.tm_mday, 1, 31),
            _field(self.month, t.tm_mon, 1, 12),
            _field(self.dow, (t.tm_wday + 1) % 7, 0, 6),
        ))

    def next_after(self, ts: Optional[float] = None) -> float:
        """Next timestamp (second granularity) matching the schedule."""
        ts = ts if ts is not None else time.time()
        t = time.localtime(ts + 1)
        # walk forward minute by minute; schedules are coarse enough for this
        t = t[:0] + (t.tm_min + 1 if t.tm_min < 59 else 0,) + t[3:]
        for _ in range(60 * 24 * 40):  # up to 40 days ahead
            t = time.strptime(time.ctime(time.mktime(t)), "%a %b %d %H:%M:%S %Y")
            if self.matches(t):
                return time.mktime(t)
            t = t[:0] + (t.tm_min + 1,) + t[3:] if t.tm_min < 59 else (
                t[:0] + (0, t.tm_hour + 1) + t[4:] if t.tm_hour < 23 else t[:0] + (0, 0) + t[4:]
            )
        raise ValueError("no matching time within 40 days")


def _field(spec: str, value: int, lo: int, hi: int) -> bool:
    if spec == "*":
        return True
    for part in spec.split(","):
        if "/" in part:
            rng, step = part.split("/", 1)
            step = int(step)
            start = lo if rng == "*" else int(rng)
            if value >= start and (value - start) % step == 0:
                return True
        elif "-" in part:
            a, b = part.split("-", 1)
            if int(a) <= value <= int(b):
                return True
        elif part.lstrip("-").isdigit() and int(part) == value:
            return True
    return False


def schedule(cron: str) -> Callable:
    """Decorator: register a function to run on a cron schedule.

    The function itself is deferred like normal; `start()` on the scheduler
    inserts the next due row, and re-inserts after each run.
    """

    def wrap(fn: Callable) -> Callable:
        from .core import defer
        expr = Cron.parse(cron)

        @defer(name=f"cron::{cron}::{fn.__name__}", queue="cron")
        def runner():
            return fn()

        runner.cron = expr
        runner.fn = fn
        return runner

    return wrap
