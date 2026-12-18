"""Fast real-weather loader with pre-interpolated 5-minute arrays for GreenhouseBench."""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Sequence

DATA_DIR = Path(__file__).resolve().parent / "weather_data"


@dataclass(frozen=True)
class WeatherStep:
    ts: str
    hour_of_day: float
    t_out: float
    rh_out: float
    rad: float
    par_out: float
    wind: float
    rain: float
    heat_em: float


class WeatherSeries:
    """Pre-interpolated 5-minute weather series for O(1) stepping."""

    def __init__(self, pack_id: str, meta: dict, steps: list[WeatherStep]):
        self.pack_id = pack_id
        self.meta = meta
        self.steps = steps

    def __len__(self) -> int:
        return len(self.steps)

    def __getitem__(self, idx: int) -> WeatherStep:
        return self.steps[idx % len(self.steps)]


_CACHE: dict[tuple[str, int], WeatherSeries] = {}


def _parse_hour(ts: str) -> float:
    # "YYYY-MM-DD HH:MM"
    try:
        hh = int(ts[11:13])
        mm = int(ts[14:16])
        return hh + mm / 60.0
    except Exception:
        return 12.0


def load_weather_pack(pack_id: str, dt_s: int = 300) -> WeatherSeries:
    """Load a cached real weather pack and linearly interpolate to dt_s."""
    key = (pack_id, dt_s)
    if key in _CACHE:
        return _CACHE[key]
    path = DATA_DIR / f"{pack_id}.json"
    if not path.exists():
        raise FileNotFoundError(
            f"Weather pack '{pack_id}' not found at {path}. "
            f"Run `python tools/build_benchmark_weather_packs.py` first."
        )
    raw = json.loads(path.read_text(encoding="utf-8"))
    rows: Sequence[list] = raw["rows"]
    src_step_s = int(raw["meta"].get("step_s", 3600))
    sub = max(1, int(round(src_step_s / dt_s)))
    steps: list[WeatherStep] = []
    n = len(rows)
    for i in range(n):
        r0 = rows[i]
        r1 = rows[min(n - 1, i + 1)]
        h0 = _parse_hour(r0[0])
        for j in range(sub):
            f = j / sub
            steps.append(
                WeatherStep(
                    ts=r0[0],
                    hour_of_day=(h0 + (j * dt_s) / 3600.0) % 24.0,
                    t_out=r0[1] + f * (r1[1] - r0[1]),
                    rh_out=r0[2] + f * (r1[2] - r0[2]),
                    rad=max(0.0, r0[3] + f * (r1[3] - r0[3])),
                    par_out=max(0.0, r0[4] + f * (r1[4] - r0[4])),
                    wind=max(0.1, r0[5] + f * (r1[5] - r0[5])),
                    rain=r0[6],
                    heat_em=r0[7] + f * (r1[7] - r0[7]),
                )
            )
    series = WeatherSeries(pack_id, raw["meta"], steps)
    _CACHE[key] = series
    return series
