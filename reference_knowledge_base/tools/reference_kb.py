"""Search, verify and refresh the greenhouse reference knowledge base."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KB = ROOT / "docs" / "knowledge_base"
REGISTRY = KB / "source_registry.yaml"


def load_registry() -> dict:
    # The registry is JSON-compatible YAML so verification has no mandatory dependency.
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def archive_root(registry: dict) -> Path:
    configured = Path(registry.get("archive_root", ""))
    return configured if configured.is_absolute() else ROOT / configured


def text_files(base: Path):
    ignored = {".git", "__pycache__", ".pytest_cache", ".venv"}
    binary_suffixes = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".xlsx", ".xls", ".parquet", ".npz", ".pt"}
    for path in base.rglob("*"):
        if not path.is_file() or any(part in ignored for part in path.parts):
            continue
        if path.suffix.lower() in binary_suffixes:
            continue
        yield path


def cmd_search(args: argparse.Namespace) -> int:
    registry = load_registry()
    q = args.query.lower()
    allowed = {args.source} if args.source else None
    if args.tier or args.license:
        allowed = set()
        for source in registry["sources"]:
            if args.tier and source.get("type") != args.tier and source.get("status") != args.tier:
                continue
            if args.license and args.license.lower() not in source.get("license_declared", "").lower():
                continue
            allowed.add(source["id"])
    subsystem = args.subsystem.lower().replace("_", "-") if args.subsystem else None
    matrix_sources = None
    if subsystem:
        matrix_sources = set()
        matrix_path = KB / "capability_matrix.csv"
        if matrix_path.exists():
            with matrix_path.open(encoding="utf-8", newline="") as f:
                for row in csv.DictReader(f):
                    haystack = " ".join(str(v) for v in row.values()).lower().replace("_", "-")
                    if subsystem in haystack:
                        matrix_sources.add(row.get("source_id", ""))
    locations = [("knowledge_base", KB)]
    for source in registry["sources"]:
        if not source.get("archive_subpath") or (allowed and source["id"] not in allowed):
            continue
        if matrix_sources is not None and source["id"] not in matrix_sources:
            continue
        p = archive_root(registry) / source["archive_subpath"]
        if p.exists():
            locations.append((source["id"], p))
    results = []
    for label, base in locations:
        for path in text_files(base):
            if subsystem and label == "knowledge_base" and subsystem not in str(path).lower().replace("_", "-"):
                continue
            try:
                lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
            except OSError:
                continue
            hits = [(i + 1, line.strip()) for i, line in enumerate(lines) if q in line.lower()]
            if hits:
                results.append((len(hits), label, path, hits[: args.max_hits]))
    for count, label, path, hits in sorted(results, reverse=True):
        print(f"[{label}] {path} ({count} hits)")
        for line_no, text in hits:
            print(f"  {line_no}: {text[:240]}")
    return 0


def cmd_verify(_: argparse.Namespace) -> int:
    registry = load_registry()
    failures = []
    for source in registry["sources"]:
        # This is an independent reference package. Local project paths are
        # provenance pointers and are intentionally not copied or required.
        if source.get("local_paths_required", False):
            for local_path in source.get("local_paths", []):
                if not (ROOT / local_path).exists():
                    failures.append(f"{source['id']}: missing local path {local_path}")
        subpath = source.get("archive_subpath")
        if not subpath:
            continue
        base = archive_root(registry) / subpath
        if not (base / ".git").exists():
            failures.append(f"{source['id']}: missing archive {base}")
            continue
        head = subprocess.check_output(["git", "-C", str(base), "rev-parse", "HEAD"], text=True).strip()
        tree = subprocess.check_output(["git", "-C", str(base), "rev-parse", "HEAD^{tree}"], text=True).strip()
        if source.get("resolved_commit") and head != source["resolved_commit"]:
            failures.append(f"{source['id']}: HEAD {head} != {source['resolved_commit']}")
        if source.get("tree_hash") and tree != source["tree_hash"]:
            failures.append(f"{source['id']}: tree {tree} != {source['tree_hash']}")
        license_file = source.get("license_file")
        if license_file:
            p = base / license_file
            if not p.exists():
                failures.append(f"{source['id']}: missing {license_file}")
            elif source.get("license_sha256") and sha256(p) != source["license_sha256"]:
                failures.append(f"{source['id']}: license hash mismatch")
    if not REGISTRY.exists() or not (KB / "capability_matrix.csv").exists():
        failures.append("knowledge base registry or capability matrix missing")
    if failures:
        print("VERIFY FAILED")
        print("\n".join(f"- {x}" for x in failures))
        return 1
    print("VERIFY OK")
    return 0


def cmd_refresh(args: argparse.Namespace) -> int:
    registry = load_registry()
    sources = registry["sources"]
    if args.source:
        sources = [s for s in sources if s["id"] == args.source]
    for source in sources:
        if not source.get("url") or not source.get("branch"):
            continue
        try:
            remote = subprocess.check_output(
                ["git", "ls-remote", source["url"], f"refs/heads/{source['branch']}"],
                text=True,
                stderr=subprocess.STDOUT,
            ).split()[0]
            state = "unchanged" if remote == source.get("resolved_commit") else "CHANGED"
            print(f"{source['id']}: {state}; pinned={source.get('resolved_commit')}; remote={remote}")
            if args.approve_update and state == "CHANGED":
                base = archive_root(registry) / source["archive_subpath"]
                subprocess.check_call(["git", "-C", str(base), "fetch", "origin", source["branch"]])
                old = source.get("resolved_commit", "unknown")
                diff = subprocess.check_output(["git", "-C", str(base), "diff", "--stat", old, remote], text=True)
                report_dir = KB / "validation" / "upstream_diffs"
                report_dir.mkdir(parents=True, exist_ok=True)
                report = report_dir / f"{source['id']}_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.md"
                report.write_text(
                    f"# Upstream diff: {source['id']}\n\n"
                    f"- Previous pinned commit: `{old}`\n"
                    f"- New remote commit: `{remote}`\n\n"
                    f"```text\n{diff}\n```\n\n"
                    "The source registry is intentionally not updated automatically. Review this report and update the pin explicitly.\n",
                    encoding="utf-8",
                )
                print(f"  diff report: {report}")
        except (subprocess.CalledProcessError, IndexError) as exc:
            print(f"{source['id']}: refresh check failed: {exc}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("search")
    p.add_argument("query")
    p.add_argument("--source")
    p.add_argument("--subsystem")
    p.add_argument("--tier")
    p.add_argument("--license")
    p.add_argument("--max-hits", type=int, default=5)
    p.set_defaults(func=cmd_search)
    p = sub.add_parser("verify")
    p.set_defaults(func=cmd_verify)
    p = sub.add_parser("refresh")
    p.add_argument("--source")
    p.add_argument("--approve-update", action="store_true")
    p.set_defaults(func=cmd_refresh)
    return args_func(parser, sub)


def args_func(parser, _: object) -> int:
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
