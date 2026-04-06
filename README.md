# deferloom

Deferred job execution for Python. Decorate a function, run it later, survive restarts.

**Status: early scaffold. Core scheduler in progress.**

```python
from deferloom import defer

@defer
def send_report(user_id: int):
    ...
```

MIT licensed.
