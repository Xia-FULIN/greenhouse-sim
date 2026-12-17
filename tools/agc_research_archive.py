"""Build/verify the non-production 2026-12-17 AGC research snapshot."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE = "docs/research_archive/20261217"
LIST = BASE + "/include_snapshot.txt"
MANIFEST = BASE + "/manifest.json"
OUTPUT = "outputs/research_backups/AGC_RESEARCH_20261217.zip"
SENSITIVE_MARKERS = (b"?token=", b"authorization: bearer ", b"-----begin private key-----")
ALLOWED = {".py", ".json", ".md", ".txt", ".csv"}
PREFIXES = ("tools/", "tests/", "docs/reports/", BASE + "/")


def validated_name(name):
    p = PurePosixPath(name)
    if p.as_posix() != name or p.is_absolute() or ".." in p.parts or "\\" in name:
        raise ValueError(f"Not a normalized relative snapshot path: {name}")
    if p.suffix not in ALLOWED or not name.startswith(PREFIXES):
        raise ValueError(f"Outside research archive scope: {name}")
    return name


def sources():
    files = [line.strip() for line in (ROOT / LIST).read_text(encoding="utf-8-sig").splitlines()
             if line.strip() and not line.lstrip().startswith("#")]
    if len(files) != len(set(files)) or MANIFEST in files:
        raise ValueError("Duplicate or recursive snapshot entry")
    for name in sorted(files):
        validated_name(name)
        p = ROOT / name
        if not p.is_file() or not p.resolve().is_relative_to(ROOT) or p.is_symlink():
            raise FileNotFoundError(name)
        b = p.read_bytes()
        # Skip own tool because it stores the deny-list as source, not as credentials.
        if name != "tools/agc_research_archive.py" and any(x in b.lower() for x in SENSITIVE_MARKERS):
            raise ValueError(f"Possible credential or session material in {name}")
        yield name, b


def chk(b):
    return sha256(b).hexdigest()


def verify(path):
    with ZipFile(path) as z:
        members = z.namelist()
        if len(members) != len(set(members)) or z.testzip() is not None:
            raise ValueError("Duplicate entries or invalid ZIP CRC")
        doc = json.loads(z.read(MANIFEST))
        expected = doc["files"]
        if set(members) != set(expected) | {MANIFEST}:
            raise ValueError("Archive does not match listed membership")
        for name,meta in expected.items():
            validated_name(name)
            b=z.read(name)
            if len(b)!=meta["bytes"] or chk(b)!=meta["sha256"]:
                raise ValueError(f"Hash mismatch: {name}")
    return len(expected), chk(path.read_bytes())


def pack(path, overwrite=False):
    if path.exists() and not overwrite:
        raise FileExistsError("Pass --overwrite only to refresh a verified research ZIP")
    entries = dict(sources())
    sha = subprocess.check_output(["git","rev-parse","HEAD"], cwd=ROOT, text=True).strip()
    doc = {"scope":"Research snapshot only. No raw datasets, production engine, website, credentials or signed URLs.",
           "date":"2026-12-17","base_git_commit":sha,"no_production_load":True,
           "original_inputs":{"agc3_release":"10.4121/21960932.v1",
             "agc3_exp2_weather_sha256":"7ee41e0f492ad7c5bc1d478e6015db44864a40dd25c37c4c4f0c8dca188b7451",
             "agc4_pretrial_release":"10.4121/e1ee9de9-6ce9-4502-a37c-34b5b1372bed.v1",
             "agc4_pretrial_local_climate_sha256":"bc90207997fa37b0017fdc0dfae9072578b785756e4a0214f8686188512c26a0",
             "agc4_pretrial_destructive_harvest_sha256":"78e0a28fdee730b241b21c5b61a2762ff06a171d42b065f0e7426eb86caa677c",
             "agc4_main_release":"10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1"},
           "files":{name:{"bytes":len(b),"sha256":chk(b)} for name,b in entries.items()}}
    payload=(json.dumps(doc,indent=2,ensure_ascii=False)+"\n").encode()
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(".building")
    with ZipFile(tmp,"w",compression=ZIP_DEFLATED,compresslevel=7) as z:
        for name,b in entries.items():z.writestr(name,b)
        z.writestr(MANIFEST,payload)
    verify(tmp)
    tmp.replace(path)
    (ROOT / MANIFEST).write_bytes(payload)
    return verify(path)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("pack","verify"))
    p.add_argument("--file",type=Path,default=ROOT/OUTPUT)
    p.add_argument("--overwrite",action="store_true")
    a=p.parse_args()
    n,s=pack(a.file,a.overwrite) if a.action=="pack" else verify(a.file)
    print(f"Verified {n} SHA-256-checked files; archive SHA-256 {s}")


if __name__=="__main__":
    main()

