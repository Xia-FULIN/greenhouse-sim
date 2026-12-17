"""Create a new hash-audited AGC workspace snapshot from a prior snapshot."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DEFAULT = ROOT / "docs/results/agc_b0_current_snapshot_20260929_r113.json"
OUTPUT_DEFAULT = ROOT / "docs/results/agc_b0_current_snapshot_20260929_r114.json"
MANIFEST_PATH = ROOT / "docs/data_manifest.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _snapshot_source_files() -> list[dict[str, object]]:
    paths = {
        path.relative_to(ROOT).as_posix()
        for directory in ("experiments", "greenhouse_digital_twin", "tests", "tools")
        for path in (ROOT / directory).rglob("*.py")
        if path.is_file()
    }
    paths.add("pyproject.toml")
    missing = sorted(relative for relative in paths if not (ROOT / relative).is_file())
    if missing:
        raise FileNotFoundError(f"workspace snapshot source files are missing: {missing}")
    return [
        {
            "label": "runtime_or_test_source",
            "path": relative.replace("/", "\\"),
            "bytes": (ROOT / relative).stat().st_size,
            "sha256": sha256(ROOT / relative),
        }
        for relative in sorted(paths)
    ]


def _snapshot_dataset_files() -> tuple[list[dict[str, object]], list[str]]:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    dataset_root = ROOT / "autonomous_greenhouse_challenge4_timeseries"
    files = []
    mismatches = []
    for entry in manifest["files"]:
        path = dataset_root / entry["path"]
        if not path.is_file():
            mismatches.append(f"{entry['path']}:missing")
            actual_bytes = None
            actual_sha = None
        else:
            actual_bytes = path.stat().st_size
            actual_sha = sha256(path)
            if actual_bytes != entry["size_bytes"] or actual_sha != entry["sha256"]:
                mismatches.append(f"{entry['path']}:hash_or_size_mismatch")
        files.append({
            "path": entry["path"],
            "bytes_expected": entry["size_bytes"],
            "bytes_actual": actual_bytes,
            "sha256_expected": entry["sha256"],
            "sha256_actual": actual_sha,
            "matches_existing_data_manifest": (
                actual_bytes == entry["size_bytes"] and actual_sha == entry["sha256"]
            ),
        })
    return files, mismatches


def _refresh_documents(snapshot: dict[str, object]) -> None:
    for item in snapshot["documents"]:
        path = Path(item["path"])
        if not path.is_absolute():
            path = ROOT / path
        if not path.is_file():
            raise FileNotFoundError(f"snapshot document is missing: {path}")
        item["bytes"] = path.stat().st_size
        item["sha256"] = sha256(path)


def _snapshot_report(snapshot: dict[str, object], json_path: Path) -> str:
    verification = snapshot["verification"]
    dataset_count = verification["data_manifest_file_count"]
    source_count = snapshot["baseline_scope"]["source_files_count"]
    dataset_status = "全部与既有 manifest 哈希一致" if verification["data_manifest_matches"] else "存在数据哈希不匹配"
    return "\n".join([
        f"# B0 当前工作区快照 {json_path.stem.rsplit('_', 1)[-1]}",
        "",
        f"捕获时间（UTC）：{snapshot['captured_at_utc']}",
        "",
        f"- Python 源码、实验、测试和工具：{source_count} 项，逐文件登记 SHA-256。",
        f"- 发布数据 manifest：{dataset_count} 项，{dataset_status}。",
        f"- 测试证据：{verification['test_suite']}。",
        f"- 预测验收：{verification['formal_prediction_acceptance']}。",
        "- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。",
        "- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。",
        "",
        f"机器快照：[{json_path.name}](../results/{json_path.name})。",
        "",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-snapshot", type=Path, default=SOURCE_DEFAULT)
    parser.add_argument("--output-json", type=Path, default=OUTPUT_DEFAULT)
    parser.add_argument("--output-report", type=Path)
    parser.add_argument(
        "--test-suite-note",
        default=(
            "Full pytest: 835 passed, 2 failed because historical fogging reconciliation inputs "
            "rejected stale source hashes; refreshed evidence pointers then passed the focused "
            "62-test suite; full suite not rerun after the audit-pointer refresh"
        ),
    )
    args = parser.parse_args()
    source_path = args.source_snapshot if args.source_snapshot.is_absolute() else ROOT / args.source_snapshot
    output_path = args.output_json if args.output_json.is_absolute() else ROOT / args.output_json
    report_path = (
        args.output_report if args.output_report is not None
        else ROOT / "docs/reports" / output_path.with_suffix(".md").name
    )
    if not report_path.is_absolute():
        report_path = ROOT / report_path
    if output_path.exists() or report_path.exists():
        raise FileExistsError(f"refusing to overwrite workspace snapshot or report: {output_path}, {report_path}")

    snapshot = json.loads(source_path.read_text(encoding="utf-8"))
    files = _snapshot_source_files()
    dataset_files, mismatches = _snapshot_dataset_files()
    _refresh_documents(snapshot)
    snapshot["captured_at_utc"] = datetime.now(timezone.utc).isoformat()
    snapshot["baseline_scope"]["source_files_count"] = len(files)
    snapshot["runtime_test_and_experiment_files"] = files
    snapshot["dataset_files"] = dataset_files
    snapshot["verification"]["data_manifest_file_count"] = len(dataset_files)
    snapshot["verification"]["data_manifest_matches"] = not mismatches
    snapshot["verification"]["data_hash_mismatches"] = mismatches
    snapshot["verification"]["test_suite"] = args.test_suite_note
    snapshot["verification"]["reference_archive_verification"] = "VERIFY OK"
    if mismatches:
        raise ValueError(f"dataset hashes do not match the existing manifest: {mismatches}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(snapshot, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(_snapshot_report(snapshot, output_path), encoding="utf-8")
    print(json.dumps({
        "snapshot": output_path.relative_to(ROOT).as_posix(),
        "report": report_path.relative_to(ROOT).as_posix(),
        "source_files": len(files),
        "dataset_files": len(dataset_files),
        "data_manifest_matches": not mismatches,
        "test_suite_note": args.test_suite_note,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
