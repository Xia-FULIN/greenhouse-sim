"""Loopback-only web adapter for the existing V1 command-side simulator.

Run: .venv/Scripts/python.exe tools/agc_climate_lab_server.py
Export hosted examples: ... --export-examples
All inputs here are user-defined scenarios, never AGC observations.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
from datetime import datetime, timedelta, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import json
import math
from pathlib import Path
import sys
import threading

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator
from greenhouse_digital_twin.data.schema import Action, Disturbance, GreenhouseState
from greenhouse_digital_twin.climate.psychrometrics import humidity_ratio_from_rh, relative_humidity_from_ratio, vpd_pa
from greenhouse_digital_twin.control.rule_based_controller import ControlTargets, RuleBasedController

SITE = ROOT / "sites/agc-climate-lab/dist"
LIMITS = {
    "temperature": (5, 40, 20), "rh": (10, 95, 75), "co2": (300, 2000, 650),
    "outdoor": (-10, 40, 12), "outdoorRh": (10, 100, 80),
    "radiation": (0, 1000, 280), "wind": (0, 15, 2.5),
    "heat": (0, 100, 25), "vent": (0, 100, 15), "screen": (0, 100, 20),
    "blackout": (0, 100, 0), "led": (0, 100, 0), "dose": (0, 100, 0),
    "hours": (1, 24, 6),
    "heatingTarget": (5, 35, 19), "ventilationTarget": (5, 40, 22),
    "humidityTarget": (30, 95, 85), "co2Target": (300, 2000, 800),
}
PRESETS = {
    "baseline": {"name": "日间基准", "vent": 15, "heat": 25},
    "ventilation": {"name": "开窗响应", "vent": 55, "heat": 25},
    "heating": {"name": "加热响应", "vent": 15, "heat": 60},
    "screen": {"name": "幕布闭合", "vent": 15, "heat": 25, "screen": 85},
    "lighting": {"name": "补光开启", "vent": 15, "heat": 25, "led": 70},
    "co2": {"name": "CO₂ 施放", "vent": 15, "heat": 25, "dose": 25},
}


def validate(payload):
    if not isinstance(payload, dict):
        raise ValueError("request must be a JSON object")
    unknown = set(payload) - set(LIMITS) - {"name", "controlMode"}
    if unknown:
        raise ValueError("unsupported fields: " + ", ".join(sorted(unknown)))
    config = {}
    for key, (low, high, default) in LIMITS.items():
        value = payload.get(key, default)
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not low <= value <= high:
            raise ValueError(f"{key} must be finite and between {low} and {high}")
        config[key] = float(value)
    name = payload.get("name", "自定义试验")
    if not isinstance(name, str) or len(name) > 80:
        raise ValueError("name must be text up to 80 characters")
    config["name"] = name
    mode = payload.get("controlMode", "manual")
    if mode not in ("manual", "setpoints"):
        raise ValueError("controlMode must be manual or setpoints")
    if mode == "setpoints" and config["heatingTarget"] > config["ventilationTarget"]:
        raise ValueError("heatingTarget cannot exceed ventilationTarget")
    config["controlMode"] = mode
    return config


def simulate(payload, progress=None):
    config = validate(payload)
    start = datetime(2024, 10, 15, 8, tzinfo=timezone.utc)
    sim = GreenhouseSimulator()
    state = sim.reset(GreenhouseState(start, config["temperature"],
        humidity_ratio_from_rh(config["temperature"], config["rh"]), config["co2"], 0,
        pipe_temperature_c=config["temperature"]))
    action = Action(heating_request=config["heat"]/100, ventilation_opening_pct=config["vent"],
        energy_screen_position_pct=config["screen"], blackout_screen_position_pct=config["blackout"],
        led_activation_pct=config["led"], co2_injection_request=config["dose"]/100)
    controller = RuleBasedController(ControlTargets(
        heating_temperature_c=config["heatingTarget"], ventilation_temperature_c=config["ventilationTarget"],
        max_humidity_pct=config["humidityTarget"], co2_target_ppm=config["co2Target"],
        led_activation_pct=config["led"], energy_screen_position_pct=config["screen"],
        blackout_screen_position_pct=config["blackout"]))
    points, energy, electricity = [], 0.0, 0.0
    def point(current, outputs=None):
        return {"minute": (current.timestamp-start).total_seconds()/60,
            "temperature": current.air_temperature_c,
            "rh": relative_humidity_from_ratio(current.air_temperature_c, current.humidity_ratio),
            "humidityRatio": current.humidity_ratio, "co2": current.co2_ppm,
            "par": current.indoor_par_umol_m2_s,
            "vpd": vpd_pa(current.air_temperature_c, current.humidity_ratio)/1000,
            "pipe": current.pipe_temperature_c,
            "screen": current.energy_screen_position_pct, "actuators": outputs or {}}
    points.append(point(state))
    if progress is not None:
        progress(points[-1], 0.0, 0.0)
    failure = None
    for _ in range(round(config["hours"]*12)):
        weather = Disturbance(state.timestamp, config["outdoor"], config["outdoorRh"],
            config["radiation"], config["wind"])
        try:
            if config["controlMode"] == "setpoints":
                action = controller.compute(state, weather)
            result = sim.step(state, action, weather, dt=300)
            candidate = point(result.next_state, result.actuator_outputs)
            if not all(math.isfinite(candidate[k]) for k in ("temperature", "rh", "co2", "par", "vpd", "humidityRatio")):
                raise ValueError("non-finite model output")
        except Exception as exc:
            failure = {"type": type(exc).__name__, "message": str(exc), "minute": points[-1]["minute"]}
            break
        state = result.next_state
        energy += float(result.diagnostics.get("heating_energy_j_m2", 0))
        electricity += float(result.diagnostics.get("led_electricity_j_m2", 0))
        points.append(candidate)
        if progress is not None:
            progress(candidate, energy/3_600_000, electricity/3_600_000)
    paths = sorted((ROOT/"greenhouse_digital_twin").rglob("*.py")) + [Path(__file__).resolve()]
    sources = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    return {"schema": "agc-climate-lab-run-v1", "name": config["name"], "config": config,
        "status": "failed_or_partial" if failure else "completed", "failure": failure,
        "engine": "GreenhouseSimulator V1 / " + ("ClimateComputerSurrogate setpoints" if config["controlMode"] == "setpoints" else "physical commands") + " / fixed weather",
        "model_status": "experimental", "promotion_status": "hold",
        "input_evidence": "user_defined_scenario_not_AGC_measurement",
        "created_at": datetime.now(timezone.utc).isoformat(), "start": start.isoformat(),
        "timezone": "UTC", "cadence_seconds": 300, "internal_step_seconds": 30,
        "heating_kwh_m2": energy/3_600_000, "lighting_kwh_m2": electricity/3_600_000,
        "source_sha256": sources, "points": points,
        "limitations": ["V1 默认参数为工程占位值，未进行本试验 AGC 校准。", "天气恒定；设备输入为物理命令，非气候计算机设定值或 VIP。", "RH 按 V1 有界观测函数显示，同时保留原始含湿比。", "隐藏热节点与 V2 候选内核尚未通过此网站运行。"]}


class Handler(SimpleHTTPRequestHandler):
    semaphore = threading.BoundedSemaphore(2)
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript", ".wasm": "application/wasm", ".css": "text/css", ".json": "application/json"}

    def json_response(self, status, value):
        data = json.dumps(value, ensure_ascii=False, allow_nan=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/api/health":
            return self.json_response(200, {"engine": "V1", "status": "connected", "model_status": "experimental"})
        super().do_GET()

    def do_POST(self):
        if self.path != "/api/simulate":
            return self.json_response(404, {"error": "not found"})
        # Only same-origin requests from this loopback UI may start simulations.
        if self.headers.get("Host") not in {"127.0.0.1:8765", "localhost:8765"}:
            return self.json_response(403, {"error": "unexpected host"})
        if self.headers.get("Origin") not in {None, "http://127.0.0.1:8765", "http://localhost:8765"}:
            return self.json_response(403, {"error": "unexpected origin"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 16384:
                raise ValueError("request size must be between 1 and 16384 bytes")
            payload = json.loads(self.rfile.read(length))
            validate(payload)
        except (ValueError, TypeError, UnicodeDecodeError) as exc:
            return self.json_response(400, {"error": str(exc)})
        if not self.semaphore.acquire(blocking=False):
            return self.json_response(429, {"error": "model is busy; try again shortly"})
        try:
            self.json_response(200, simulate(payload))
        except Exception as exc:
            self.json_response(500, {"error": str(exc)})
        finally:
            self.semaphore.release()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--export-examples", action="store_true")
    args = parser.parse_args()
    if args.export_examples:
        examples = {key: simulate(value) for key, value in PRESETS.items()}
        (SITE/"examples.json").write_text(json.dumps(examples, ensure_ascii=False, allow_nan=False), encoding="utf-8")
        print(json.dumps({k: {"status": v["status"], "points": len(v["points"])} for k, v in examples.items()}))
    else:
        print("AGC Climate Lab: http://127.0.0.1:8765", flush=True)
        ThreadingHTTPServer(("127.0.0.1", 8765), partial(Handler, directory=str(SITE))).serve_forever()


if __name__ == "__main__":
    main()
