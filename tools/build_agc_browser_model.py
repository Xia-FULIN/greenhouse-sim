"""Package the unchanged project Python model and pinned Pyodide runtime for Sites."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "sites/agc-climate-lab/dist"
VERSION = "0.27.7"
RUNTIME = DIST / "runtime"
FILES = ("pyodide.js", "pyodide.asm.js", "pyodide.asm.wasm", "python_stdlib.zip", "pyodide-lock.json")


def fetch(name):
    path = RUNTIME / name
    if not path.is_file():
        with urllib.request.urlopen(f"https://cdn.jsdelivr.net/pyodide/v{VERSION}/full/{name}", timeout=120) as response:
            path.write_bytes(response.read())
    return name, path.stat().st_size


def main():
    RUNTIME.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        print(dict(pool.map(fetch, FILES)))
    # Preserve upstream notices alongside the unmodified interpreter assets.
    for name, url in {
        "PYODIDE-LICENSE.txt": f"https://raw.githubusercontent.com/pyodide/pyodide/{VERSION}/LICENSE",
        "PYTHON-LICENSE.txt": "https://raw.githubusercontent.com/python/cpython/v3.12.7/LICENSE",
    }.items():
        if not (RUNTIME/name).is_file():
            with urllib.request.urlopen(url, timeout=60) as response:
                (RUNTIME/name).write_bytes(response.read())
    paths = sorted((ROOT / "greenhouse_digital_twin").rglob("*.py"))
    paths += [ROOT / "tools/agc_climate_lab_server.py"]
    manifest = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    with zipfile.ZipFile(DIST / "model.zip", "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        for path in paths:
            info = zipfile.ZipInfo(path.relative_to(ROOT).as_posix(), date_time=(2026, 10, 14, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            bundle.writestr(info, path.read_bytes())
        bundle.writestr("tools/__init__.py", "")
    runtime_manifest = {name: hashlib.sha256((RUNTIME/name).read_bytes()).hexdigest() for name in FILES}
    (DIST / "model-manifest.json").write_text(json.dumps({
        "schema": "agc-browser-model-manifest-v1", "pyodide_version": VERSION,
        "model_archive_sha256": hashlib.sha256((DIST/"model.zip").read_bytes()).hexdigest(),
        "source_sha256": manifest, "runtime_sha256": runtime_manifest,
        "runtime_source": f"https://cdn.jsdelivr.net/pyodide/v{VERSION}/full/",
        "model_status": "experimental", "promotion_status": "hold",
    }, indent=2), encoding="utf-8")
    print("Packaged", len(paths), "Python files; archive", (DIST/"model.zip").stat().st_size)


if __name__ == "__main__":
    main()
