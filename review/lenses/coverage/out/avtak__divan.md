---
repo: avtak__divan
lens: coverage
---
## Items

### technique: divan stores only absolute deadline dates and never a countdown; a session-start hook computes 'today', 'tomorrow', 'in N days' or 'overdue' fresh each session
file: `DEADLINES.md`
> **Rule 2: write the obligation, never the countdown.** "Tomorrow" or "in 16 days" is true for one day. `scripts/hooks/context.py` computes it at every session start.
file: `scripts/hooks/context.py`
> def day_phrase(days: int) -> str:
>     if days < 0:
>         return f"{-days} day(s) overdue"
>     return {0: "today", 1: "tomorrow"}.get(days, f"in {days} days")
decision: context-engineering/8 (mechanism): Time standing that is pushed must be recomputed from the clock at delivery, never stored as relative text that goes stale.
