"""Wall time of retained AGC observations, independent of valid-sample count."""
from datetime import datetime
from functools import lru_cache


@lru_cache(maxsize=180000)
def slot(ts: str) -> int:
    if ts.startswith("d"):
        return round(float(ts[1:]) * 288)
    return round((datetime.fromisoformat(ts) - datetime(1899, 12, 30)).total_seconds() / 300)


def coverage(times):
    steps = [slot(t) for t in times]
    gaps = [b-a-1 for a,b in zip(steps,steps[1:])]
    return dict(samples=len(steps), missing_steps=sum(max(0,g) for g in gaps),
                max_gap_minutes=max([0,*gaps])*5, non_increasing=sum(g<0 for g in gaps))
