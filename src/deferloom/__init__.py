"""deferloom: deferred job execution for Python."""
from .core import defer, Task, TaskSpec
from .scheduler import Scheduler
from .cron import schedule, Cron

__version__ = "0.2.0"
__all__ = ["defer", "Task", "TaskSpec", "Scheduler", "schedule", "Cron", "__version__"]
