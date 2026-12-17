"""Materialize verified historical single-action artifacts from Git blobs.

This one-off recovery writes only new, explicitly named files and refuses to
overwrite either target. The source blobs are unreferenced in the current Git
object database, so all byte and metadata checks happen before the first write.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import subprocess
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class HistoricalBlob:
    object_id: str
    sha256: str
    byte_count: int
    relative_target: str
    artifact_kind: str


HISTORICAL_BLOBS = (
    HistoricalBlob(
        object_id="0ea0da5930eadd9b229ee39ca1c1e8b4c01620b6",
        sha256="86604c74a079764408118d483cd342ccb49f3f5314ddfe4d6604173d61a9c78d",
        byte_count=986_469,
        relative_target="docs/results/agc_b1_single_action_effect_matrix_recovered_20260929_r1.json",
        artifact_kind="json",
    ),
    HistoricalBlob(
        object_id="eb85600a3820519254ae3e47f1e291e3940a495f",
        sha256="ba8b014a919d6a0d1d9153fff62352543b1dbe10274b342ea2234f5ed303046b",
        byte_count=2_194,
        relative_target="docs/reports/agc_b1_single_action_effect_matrix_recovered_20260929_r1.md",
        artifact_kind="markdown",
    ),
)


def _read_and_validate(repo_root: Path, item: HistoricalBlob) -> bytes:
    completed = subprocess.run(
        ["git", "-C", str(repo_root), "cat-file", "blob", item.object_id],
        check=True,
        capture_output=True,
    )
    payload = completed.stdout
    if len(payload) != item.byte_count:
        raise ValueError(
            f"Git blob {item.object_id} byte length mismatch: "
            f"expected {item.byte_count}, got {len(payload)}"
        )
    digest = hashlib.sha256(payload).hexdigest()
    if digest != item.sha256:
        raise ValueError(
            f"Git blob {item.object_id} SHA-256 mismatch: expected {item.sha256}, got {digest}"
        )
    if item.artifact_kind == "json":
        parsed: dict[str, Any] = json.loads(payload)
        if parsed.get("schema") != "agc-b1-single-action-effect-matrix-v1":
            raise ValueError("recovered JSON has an unexpected schema")
        if parsed.get("generated_at_utc") != "2026-09-29T01:44:06.994523+00:00":
            raise ValueError("recovered JSON does not have the expected historical generation time")
    elif item.artifact_kind == "markdown":
        text = payload.decode("utf-8")
        if not text.startswith("# B1/B2 ") or "mugrow" not in text:
            raise ValueError("recovered Markdown does not match the historical single-action report")
    else:
        raise ValueError(f"unsupported historical artifact kind: {item.artifact_kind}")
    return payload


def materialize_historical_matrix_blobs(
    *, repo_root: Path = ROOT,
    output_root: Path = ROOT,
) -> list[dict[str, object]]:
    """Write the verified JSON/report pair to new paths without overwriting."""

    targets = [output_root / item.relative_target for item in HISTORICAL_BLOBS]
    existing = [str(path) for path in targets if path.exists()]
    if existing:
        raise FileExistsError(
            "historical recovery refuses to overwrite existing targets: " + ", ".join(existing)
        )
    payloads = [_read_and_validate(repo_root, item) for item in HISTORICAL_BLOBS]

    written: list[Path] = []
    try:
        for path, payload in zip(targets, payloads):
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(payload)
            written.append(path)
    except Exception:
        # Roll back only files created by this invocation; never touch preexisting targets.
        for path in written:
            path.unlink(missing_ok=True)
        raise

    return [
        {
            "object_id": item.object_id,
            "path": item.relative_target,
            "byte_count": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
            "artifact_kind": item.artifact_kind,
        }
        for item, payload in zip(HISTORICAL_BLOBS, payloads)
    ]


if __name__ == "__main__":
    print(json.dumps(
        materialize_historical_matrix_blobs(),
        ensure_ascii=False,
        indent=2,
    ))
