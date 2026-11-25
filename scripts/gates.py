"""Run delivery gates and write a machine-readable report."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def fingerprint():
    paths = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
    )
    digest = hashlib.sha256()
    for raw in sorted(set(paths.split(b"\0")) - {b""}):
        path = ROOT / os.fsdecode(raw)
        digest.update(raw + b"\0")
        if path.is_symlink():
            digest.update(b"link\0" + os.fsencode(os.readlink(path)))
        elif path.is_file():
            digest.update(hashlib.sha256(path.read_bytes()).digest())
        digest.update(b"\0")
    return digest.hexdigest()


def check(gate, manifest, reviews, revision):
    gate_id = gate["id"]
    entry = manifest.get(gate_id, {})
    if entry.get("applicable") is False:
        if gate["conditional"] and str(entry.get("reason", "")).strip():
            return "inapplicable", entry["reason"]
        return "fail", "Missing justification or gate is mandatory"
    command = entry.get("command")
    if command:
        if not isinstance(command, list) or not all(
            isinstance(arg, str) and arg for arg in command
        ):
            return "fail", "Expected a nonempty argument array"
        context = os.environ.copy()
        context["FACTORY_COVERAGE_MIN"] = str(gate.get("coverage_min", 0))
        try:
            completed = subprocess.run(command, cwd=ROOT, env=context, timeout=900)
        except (OSError, subprocess.TimeoutExpired) as error:
            return "blocked", str(error)
        return ("pass" if completed.returncode == 0 else "fail",
                f"Exit code {completed.returncode}")
    if gate["automated"]:
        return "blocked", "Missing verification command"
    review = reviews.get(gate_id, {})
    if (review.get("source") == revision and review.get("status") == "pass"
            and str(review.get("reviewer", "")).strip()
            and str(review.get("evidence", "")).strip()):
        return "pass", review["evidence"]
    return "blocked", "Missing passing review evidence for this source snapshot"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["prototype", "mvp", "production-ready"])
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--reviews", type=Path)
    parser.add_argument("--fingerprint", action="store_true")
    parser.add_argument("--automated-only", action="store_true")
    args = parser.parse_args()
    revision = fingerprint()
    if args.fingerprint:
        print(revision)
        return 0
    if args.manifest is None:
        parser.error("--manifest is required to run gates")
    profile = json.loads((ROOT / "profiles" / f"{args.mode}.json").read_text())
    manifest = json.loads(args.manifest.read_text())
    reviews = json.loads(args.reviews.read_text()) if args.reviews else {}
    results = {}
    for gate in profile["gates"]:
        entry = manifest.get(gate["id"], {})
        if args.automated_only and not gate["automated"] and not entry:
            status, detail = "deferred", "Review required before release"
        else:
            status, detail = check(gate, manifest, reviews, revision)
        results[gate["id"]] = {"status": status, "detail": detail}
        print(f'{gate["id"]}: {status} — {detail}', flush=True)
    unchanged = fingerprint() == revision
    report_dir = ROOT / ".factory"
    report_dir.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=report_dir, delete=False) as report:
        json.dump({"source": revision, "unchanged": unchanged, "mode": args.mode, "automated_only": args.automated_only,
                   "gates": results}, report, indent=2)
    Path(report.name).replace(report_dir / f"{args.mode}.json")
    if not unchanged:
        print("Source changed during gate execution")
    return int(not unchanged or any(
        result["status"] in {"fail", "blocked"} for result in results.values()
    ))


if __name__ == "__main__":
    raise SystemExit(main())
