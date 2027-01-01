#!/usr/bin/env python3
"""Seal and verify numbered done-criteria with SHA-256.

Stdlib only. Seal criteria before work, verify afterwards that they
were not silently rewritten, and record amendments with a reason.

  python3 scripts/kunci-kriteria.py kunci --kriteria FILE --kunci LOCK
  python3 scripts/kunci-kriteria.py artefak --kriteria FILE --kunci LOCK --artefak PATH
  python3 scripts/kunci-kriteria.py cek --kriteria FILE --kunci LOCK
  python3 scripts/kunci-kriteria.py amendemen --kriteria FILE --kunci LOCK --alasan TEXT
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import sys

SCHEMA = 1
NUMBERED = re.compile(r"^\s*(?:K)?\d+\.\s+\S", re.M)


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    sys.exit(1)


def sha256_file(path):
    target = pathlib.Path(path)
    if not target.is_file():
        fail(f"file missing: {path}")
    data = target.read_bytes()
    if not data.strip():
        fail(f"file empty: {path}")
    return hashlib.sha256(data).hexdigest(), len(data), data


def require_numbered_criteria(path, data):
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        fail(f"criteria is not valid UTF-8: {path}")
    found = False
    for line in text.splitlines():
        if not line.strip():
            continue
        if line[:1] in (" ", "\t"):
            continue
        if NUMBERED.match(line) is None:
            fail("each criteria item must be numbered (for example '1.' or 'K1.')")
        found = True
    if not found:
        fail("criteria must be numbered (for example '1.' or 'K1.')")
    return sum(
        1 for line in text.splitlines()
        if line.strip() and line[:1] not in (" ", "\t") and NUMBERED.match(line)
    )


def merge_artefacts(payload, paths):
    existing = {item["path"]: item for item in payload["artefacts"]}
    for record in artefact_records(paths):
        previous = existing.get(record["path"])
        if previous and previous["sha256"] != record["sha256"]:
            fail(f"artefact already recorded with a different hash: {record['path']}")
        existing[record["path"]] = record
    payload["artefacts"] = list(existing.values())


def load_lock(path):
    lock_path = pathlib.Path(path)
    if not lock_path.is_file():
        fail(f"lock missing: {path}")
    try:
        payload = json.loads(lock_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(f"lock unreadable: {exc}")
    if payload.get("schema") != SCHEMA:
        fail(f"unsupported lock schema: {payload.get('schema')!r}")
    if not payload.get("criteria_sha256"):
        fail("lock missing criteria_sha256")
    payload.setdefault("amendments", [])
    payload.setdefault("artefacts", [])
    return payload


def write_lock(path, payload):
    pathlib.Path(path).write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def expected_criteria_hash(payload):
    if payload["amendments"]:
        return payload["amendments"][-1]["criteria_sha256"]
    return payload["criteria_sha256"]


def artefact_records(paths):
    records = []
    for path in paths or []:
        digest, size, _ = sha256_file(path)
        records.append({"path": path, "sha256": digest, "bytes": size})
    return records


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(
        microsecond=0).isoformat()


def cmd_kunci(args):
    lock_path = pathlib.Path(args.kunci)
    if lock_path.exists():
        fail(f"lock already exists, refuse to reseal: {args.kunci}")
    digest, size, data = sha256_file(args.kriteria)
    item_count = require_numbered_criteria(args.kriteria, data)
    payload = {
        "schema": SCHEMA,
        "sealed_at": now(),
        "criteria_path": args.kriteria,
        "criteria_sha256": digest,
        "criteria_bytes": size,
        "item_count": item_count,
        "artefacts": artefact_records(args.artefak),
        "amendments": [],
    }
    write_lock(args.kunci, payload)
    print(f"sealed criteria_sha256={digest}")


def cmd_cek(args):
    payload = load_lock(args.kunci)
    digest, _, data = sha256_file(args.kriteria)
    require_numbered_criteria(args.kriteria, data)
    expected = expected_criteria_hash(payload)
    if digest != expected:
        fail("criteria hash mismatch: criteria changed without a logged amendment")
    recorded = {item["path"]: item["sha256"] for item in payload["artefacts"]}
    if args.artefak is not None:
        missing = [path for path in recorded if path not in args.artefak]
        extra = [path for path in args.artefak if path not in recorded]
        if missing:
            fail("cek --artefak omitted recorded artefact: " + ", ".join(missing))
        if extra:
            fail("artefact not in lock: " + ", ".join(extra))
    for path, expected_hash in recorded.items():
        current, _, _ = sha256_file(path)
        if current != expected_hash:
            fail(f"artefact hash mismatch: {path}")
    print(f"ok criteria_sha256={payload['criteria_sha256']} "
          f"current_sha256={digest} amendments={len(payload['amendments'])}")


def cmd_amendemen(args):
    reason = (args.alasan or "").strip()
    if not reason:
        fail("amendment reason is required")
    payload = load_lock(args.kunci)
    digest, size, data = sha256_file(args.kriteria)
    item_count = require_numbered_criteria(args.kriteria, data)
    previous = expected_criteria_hash(payload)
    if digest == previous:
        fail("criteria unchanged; refuse empty amendment")
    previous_count = payload.get("item_count")
    if previous_count is None and payload["amendments"]:
        previous_count = payload["amendments"][-1].get("item_count")
    if previous_count is not None and item_count < previous_count and not args.longgar:
        fail("amendment drops numbered criteria; pass --longgar only with owner approval")
    payload["item_count"] = item_count
    payload["amendments"].append({
        "at": now(),
        "reason": reason,
        "loosens": bool(args.longgar),
        "previous_sha256": previous,
        "criteria_sha256": digest,
        "criteria_bytes": size,
        "item_count": item_count,
    })
    if args.artefak:
        merge_artefacts(payload, args.artefak)
    write_lock(args.kunci, payload)
    print(f"amended criteria_sha256={digest} previous_sha256={previous}")


def cmd_artefak(args):
    if not args.artefak:
        fail("at least one --artefak path is required")
    payload = load_lock(args.kunci)
    digest, _, data = sha256_file(args.kriteria)
    require_numbered_criteria(args.kriteria, data)
    if digest != expected_criteria_hash(payload):
        fail("criteria hash mismatch: criteria changed without a logged amendment")
    merge_artefacts(payload, args.artefak)
    write_lock(args.kunci, payload)
    print("recorded artefacts=" + ",".join(
        f"{item['path']}:{item['sha256']}" for item in payload["artefacts"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    kunci = sub.add_parser("kunci", help="seal criteria before work")
    kunci.add_argument("--kriteria", required=True)
    kunci.add_argument("--kunci", required=True)
    kunci.add_argument("--artefak", action="append", default=[])
    kunci.set_defaults(func=cmd_kunci)

    artefak = sub.add_parser("artefak", help="record artefact hashes after work")
    artefak.add_argument("--kriteria", required=True)
    artefak.add_argument("--kunci", required=True)
    artefak.add_argument("--artefak", action="append", default=[])
    artefak.set_defaults(func=cmd_artefak)

    cek = sub.add_parser("cek", help="verify sealed criteria")
    cek.add_argument("--kriteria", required=True)
    cek.add_argument("--kunci", required=True)
    cek.add_argument("--artefak", action="append", default=None)
    cek.set_defaults(func=cmd_cek)

    amend = sub.add_parser("amendemen", help="log a criteria amendment")
    amend.add_argument("--kriteria", required=True)
    amend.add_argument("--kunci", required=True)
    amend.add_argument("--alasan", required=True)
    amend.add_argument("--longgar", action="store_true")
    amend.add_argument("--artefak", action="append", default=[])
    amend.set_defaults(func=cmd_amendemen)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
