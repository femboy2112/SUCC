#!/usr/bin/env python3
"""Replay the selected Main XXVII standalone probes against their frozen receipts."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = Path("research/2026-12-07")

# Each row identifies a donor's active namespace and exact standalone fixtures.
# A pair supplies a nonstandard receipt name. Other names replace _probe with _receipt.
GROUPS = (
    (749, "principia_talisman_sweep", (
        ("probe.js", "receipt.json"), ("independent_probe.py", "independent_receipt.txt"))),
    (748, "interferentia_talisman", ("fresh_probe.js", "observer_probe.js", "decoder_probe.js")),
    (747, "principia_talisman_conductor", (
        "local_probe.js", "shell_probe.js", "history_probe.js",
        ("independent_three.py", "independent_three_receipt.txt"))),
    (746, "principia_talisman", ("source_probe.js", "model_probe.js", "innovation_probe.js", "signs_probe.js")),
    (743, "interferentia_horizon", ("source_probe.py", "observer_probe.js")),
    (737, "interferentia_global_observer_pr737", (
        "independent_probe.py", "entropy_probe.js", "adaptive_probe.js", "frame_probe.js", "refined_probe.js")),
    (738, "interferentia_global_observer_pr738", (
        ("independent_probe.py", "independent_receipt.txt"), "observer_probe.js", "source_probe.js")),
    (741, "persistent_mode_boundaries", (
        ("primitive_collisions.py", "primitive_collisions.json"), ("primitive_energy.py", "primitive_energy.json"),
        ("single_residue_energy.py", "single_residue_energy_receipt.json"))),
    (744, "interferentia_mixed_history", (
        "compact_probe.py", "conductor_probe.js", "mixed_probe.js", "tail_probe.js", "analytic_rival_probe.js")),
    (745, "bbp_observer_talisman", ("nibble_probe.py", "withdrawal_probe.py", "compass_probe.py")),
)


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fixtures():
    for number, directory, inputs in GROUPS:
        for item in inputs:
            if isinstance(item, tuple):
                script, receipt = item
            else:
                script = item
                receipt = Path(script).stem.removesuffix("_probe") + "_receipt.json"
            yield number, RESEARCH / directory / script, RESEARCH / directory / receipt


def json_value(data: bytes):
    def number(value: str):
        return ("number", Decimal(value))

    def object_value(pairs):
        if len({key for key, _ in pairs}) != len(pairs):
            raise ValueError("duplicate JSON object key")
        return dict(pairs)

    def reject_constant(value: str):
        raise ValueError(f"nonstandard JSON value {value}")

    return json.loads(data, parse_float=number, parse_int=number, object_pairs_hook=object_value,
                      parse_constant=reject_constant)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="new directory outside the repository")
    parser.add_argument("--jobs", type=int, default=1, help="simultaneous independent processes")
    args = parser.parse_args()
    out = args.out.resolve()
    if out == ROOT or ROOT in out.parents or out.exists() or args.jobs < 1:
        parser.error("use a fresh external directory and a positive job count")
    if git("status", "--porcelain", "--untracked-files=no"):
        parser.error("tracked checkout has uncommitted changes")
    head = git("rev-parse", "HEAD").decode().strip()
    tree = git("rev-parse", "HEAD^{tree}").decode().strip()
    node = subprocess.check_output(["node", "--version"], text=True).strip()
    env = dict(os.environ, PYTHONPATH=str(ROOT), OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    out.mkdir(parents=True)

    def replay(fixture):
        number, script, receipt = fixture
        name = f"{number}-{script.stem}"
        source_blob = git("rev-parse", f"{head}:{script}").decode().strip()
        receipt_blob = git("rev-parse", f"{head}:{receipt}").decode().strip()
        expected = git("cat-file", "blob", receipt_blob)
        if git("hash-object", str(script)).decode().strip() != source_blob:
            raise RuntimeError(f"checkout differs from committed source {script}")
        command = ["node" if script.suffix == ".js" else sys.executable, str(script)]
        start = time.monotonic()
        with (out / f"{name}.stderr").open("wb") as errors, (out / f"{name}.stdout").open("wb") as stdout:
            proc = subprocess.run(command, cwd=ROOT, env=env, stdout=stdout, stderr=errors, check=False)
        actual = (out / f"{name}.stdout").read_bytes()
        diagnostic = ""
        try:
            if receipt.suffix == ".json":
                matches = json_value(actual) == json_value(expected)
            else:
                matches = actual.removesuffix(b"\n") == expected.removesuffix(b"\n")
        except (ValueError, UnicodeError) as error:
            matches, diagnostic = False, str(error)
        passed = proc.returncode == 0 and matches
        row = dict(pr=number, source=str(script), receipt=str(receipt), source_blob=source_blob,
                   receipt_blob=receipt_blob, command=command, seconds=round(time.monotonic() - start, 3),
                   exit_code=proc.returncode, comparison_diagnostic=diagnostic, exact_values_match=matches,
                   stdout_sha256=sha256(actual), expected_sha256=sha256(expected),
                   stderr_sha256=sha256((out / f"{name}.stderr").read_bytes()),
                   status="PASS" if passed else "FAIL")
        (out / f"{name}.json").write_text(json.dumps(row, indent=2) + "\n")
        print(row["status"], name, flush=True)
        return row

    with ThreadPoolExecutor(max_workers=args.jobs) as executor:
        rows = list(executor.map(replay, fixtures()))
    unchanged = git("rev-parse", "HEAD").decode().strip() == head and not git(
        "status", "--porcelain", "--untracked-files=no")
    passed = unchanged and all(row["status"] == "PASS" for row in rows)
    summary = dict(head=head, tree=tree, python=sys.version, node=node, platform=platform.platform(),
                   tracked_candidate_unchanged=unchanged, commands=rows, status="PASS" if passed else "FAIL")
    (out / "receipt.json").write_text(json.dumps(summary, indent=2) + "\n")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
