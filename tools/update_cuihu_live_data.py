"""Lightweight zero-dependency updater for GitHub Actions (hourly Cuihu GH12 live sync).

Reads existing `js/cuihu_beijing_data.js` to preserve static historical validations,
MCGS pipe ground-truth observations (through 2026-12-28), and Feishu weekly strategy,
while refreshing:
  1. Past 14-day real indoor/outdoor hourly sensor series (091112220001 / 091112220002)
  2. Latest real-time indoor/outdoor readings
  3. Latest 7-day Open-Meteo weather forecast & platform setpoints
  4. Latest 2026-2027 harvest & phenotype summary
"""
from __future__ import annotations

import json
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_JS = ROOT / "js" / "cuihu_beijing_data.js"
BASE = "http://116.63.202.168/cuihu"
TZ_BJ = timezone(timedelta(hours=8))


def api_get(path: str) -> dict:
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "CuihuTwinSync/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))


def api_post(path: str, payload: dict) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        BASE + path,
        data=data,
        headers={"Content-Type": "application/json", "User-Agent": "CuihuTwinSync/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def _latest_map(obj: dict) -> dict[str, float]:
    res: dict[str, float] = {}
    items = obj.get("readings") or obj.get("metrics") or obj.get("items") or []
    for m in items:
        fid, val = m.get("field_id"), m.get("value")
        if fid and val is not None:
            try:
                res[fid] = round(float(val), 2)
            except (TypeError, ValueError):
                pass
    return res


def main() -> None:
    if not DATA_JS.exists():
        raise FileNotFoundError(f"Missing baseline {DATA_JS}")

    raw_js = DATA_JS.read_text(encoding="utf-8")
    payload = json.loads(raw_js[raw_js.index("{") : raw_js.rindex("}") + 1])

    # Preserve existing MCGS ground-truth pipe temperatures keyed by (date, hour)
    old_tl = (payload.get("live") or {}).get("timeline") or {}
    saved_rail: dict[tuple[str, int], float] = {}
    saved_gro: dict[tuple[str, int], float] = {}
    old_dates = old_tl.get("dates") or []
    old_hours = old_tl.get("hours") or []
    old_rail = old_tl.get("t_rail_obs") or []
    old_gro = old_tl.get("t_gro_obs") or []
    for i in range(min(len(old_dates), len(old_hours))):
        key = (old_dates[i], int(old_hours[i]))
        if i < len(old_rail) and old_rail[i] is not None:
            saved_rail[key] = float(old_rail[i])
        if i < len(old_gro) and old_gro[i] is not None:
            saved_gro[key] = float(old_gro[i])

    now_bj = datetime.now(TZ_BJ).replace(minute=0, second=0, microsecond=0)
    t_past_start = now_bj - timedelta(days=14)
    start_s = t_past_start.strftime("%Y-%m-%d")
    end_s = (now_bj + timedelta(days=7)).strftime("%Y-%m-%d")

    tc = api_get(f"/api/analytics/temperature-comparison?start={start_s}&end={end_s}&resolution=chart")
    crop = api_get("/api/crop/overview")
    latest_in = api_get("/api/sensors/latest?device_num=091112220001")
    latest_out = api_get("/api/sensors/latest?device_num=091112220002")

    series_req = [
        {"device_num": "091112220001", "field_id": "airTemperature", "unit": "℃"},
        {"device_num": "091112220001", "field_id": "airHumidity", "unit": "%"},
        {"device_num": "091112220001", "field_id": "concentrationCo2", "unit": "ppm"},
        {"device_num": "091112220002", "field_id": "environmentTemperature", "unit": "℃"},
        {"device_num": "091112220002", "field_id": "environmentHumidity", "unit": "%"},
        {"device_num": "091112220002", "field_id": "gfusz", "unit": "w/㎡"},
        {"device_num": "091112220002", "field_id": "pjfs", "unit": "m/s"},
    ]
    past_by_hr: dict[str, dict[str, list[float]]] = {}
    s_keys = ["t_in", "rh_in", "co2_in", "t_out", "rh_out", "rad_out", "wind_out"]
    t_mid = now_bj - timedelta(days=7)
    for w_s, w_e in ((t_past_start, t_mid), (t_mid, now_bj + timedelta(hours=1))):
        sens = api_post(
            "/api/sensors/history/batch",
            {
                "start": w_s.isoformat(),
                "end": w_e.isoformat(),
                "series": series_req,
                "sampling": "mean",
                "max_points": 2016,
            },
        )
        for k, s_obj in zip(s_keys, sens.get("series", [])):
            for pt in s_obj.get("points", []):
                ts_s = pt.get("time") or pt.get("bucket_start") or pt.get("at")
                val = pt.get("value")
                if ts_s is None or val is None:
                    continue
                hk = datetime.fromisoformat(ts_s).strftime("%Y-%m-%d %H:00")
                past_by_hr.setdefault(hk, {}).setdefault(k, []).append(float(val))

    alg_by_hr = {}
    for a in tc.get("algorithm", []):
        at = a.get("at")
        if at:
            hk = datetime.fromisoformat(at).strftime("%Y-%m-%d %H:00")
            alg_by_hr[hk] = float(a.get("heat_setpoint", 19.0))

    weather_by_hr = {}
    for w in tc.get("weather", []):
        at = w.get("at")
        if at:
            hk = datetime.fromisoformat(at).strftime("%Y-%m-%d %H:00")
            weather_by_hr[hk] = {
                "t_out": float(w.get("temperature_2m", 0.0)),
                "rh_out": float(w.get("relative_humidity_2m", 45.0)),
                "rad_out": max(0.0, float(w.get("shortwave_radiation", 0.0))),
                "wind_out": max(0.2, float(w.get("wind_speed_10m", 1.5))),
                "rain_out": max(0.0, float(w.get("precipitation", 0.0))),
            }

    all_hrs = sorted(set(past_by_hr.keys()) | set(weather_by_hr.keys()))
    now_key = now_bj.strftime("%Y-%m-%d %H:00")
    timeline: dict[str, list] = {
        "labels": [],
        "dates": [],
        "hours": [],
        "is_forecast": [],
        "t_in_obs": [],
        "rh_in_obs": [],
        "t_rail_obs": [],
        "t_gro_obs": [],
        "t_out": [],
        "rh_out": [],
        "rad_out": [],
        "wind_out": [],
        "rain_out": [],
        "alg_setpoint": [],
    }
    now_idx = 0

    def _m(lst: list[float]):
        return round(sum(lst) / len(lst), 2) if lst else None

    for hk in all_hrs:
        dt = datetime.strptime(hk, "%Y-%m-%d %H:%M").replace(tzinfo=TZ_BJ)
        if dt < t_past_start:
            continue
        is_fc = hk > now_key
        if hk <= now_key:
            now_idx = len(timeline["labels"])
        pb = past_by_hr.get(hk, {})
        wb = weather_by_hr.get(hk, {})

        d_str = dt.strftime("%Y-%m-%d")
        hr_i = dt.hour
        timeline["labels"].append(dt.strftime("%m-%d %H:%M"))
        timeline["dates"].append(d_str)
        timeline["hours"].append(hr_i)
        timeline["is_forecast"].append(is_fc)
        timeline["t_in_obs"].append(_m(pb.get("t_in", [])) if not is_fc else None)
        timeline["rh_in_obs"].append(_m(pb.get("rh_in", [])) if not is_fc else None)
        timeline["t_rail_obs"].append(saved_rail.get((d_str, hr_i)) if not is_fc else None)
        timeline["t_gro_obs"].append(saved_gro.get((d_str, hr_i)) if not is_fc else None)
        timeline["t_out"].append(
            _m(pb.get("t_out", [])) if (not is_fc and pb.get("t_out")) else (round(wb["t_out"], 2) if wb else None)
        )
        timeline["rh_out"].append(
            _m(pb.get("rh_out", [])) if (not is_fc and pb.get("rh_out")) else (round(wb["rh_out"], 1) if wb else None)
        )
        timeline["rad_out"].append(
            _m(pb.get("rad_out", [])) if (not is_fc and pb.get("rad_out")) else (round(wb["rad_out"], 1) if wb else 0.0)
        )
        timeline["wind_out"].append(
            _m(pb.get("wind_out", [])) if (not is_fc and pb.get("wind_out")) else (round(wb["wind_out"], 2) if wb else 1.5)
        )
        timeline["rain_out"].append(round(wb.get("rain_out", 0.0), 2) if wb else 0.0)
        timeline["alg_setpoint"].append(alg_by_hr.get(hk))

    gh12_harvest = [
        r
        for r in crop.get("yield_harvest", [])
        if r.get("season") == "2026-2027"
        and r.get("greenhouse") == "12号温室"
        and r.get("cumulative_yield_kg") is not None
    ]
    cum_yield_kg = round(float(gh12_harvest[-1]["cumulative_yield_kg"]), 1) if gh12_harvest else None
    dap_now = (now_bj.date() - datetime(2026, 9, 12).date()).days

    fc_days = [
        {
            "date": d.get("date"),
            "weather_type": d.get("weather_type", ""),
            "light_tier": d.get("light_tier", ""),
            "dli": d.get("dli"),
            "source": d.get("source", ""),
            "priority": d.get("priority", ""),
            "stage": (d.get("basis") or {}).get("stage", ""),
        }
        for d in tc.get("days", [])
    ]

    payload["live"] = {
        "synced_at": datetime.now(TZ_BJ).isoformat(),
        "forecast_batch_id": tc.get("forecast_batch_id"),
        "forecast_status": tc.get("forecast_status"),
        "dap": dap_now,
        "cum_yield_kg": cum_yield_kg,
        "latest_indoor": _latest_map(latest_in),
        "latest_outdoor": _latest_map(latest_out),
        "now_idx": now_idx,
        "forecast_days": fc_days,
        "timeline": timeline,
    }

    DATA_JS.write_text(
        "window.CUIHU_BEIJING_DATA = " + json.dumps(payload, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    print(
        f"Synced Cuihu GH12 live data: {len(timeline['labels'])} pts, now_idx={now_idx}, "
        f"batch={tc.get('forecast_batch_id')}, DAP={dap_now}, yield={cum_yield_kg} kg"
    )


if __name__ == "__main__":
    main()
