"""Reproduce this packet's finite probes and the three short repository gates.

The full unittest gate has a separately preserved baseline timeout receipt.
This runner does not turn that incomplete gate into a passing one.
"""

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from importlib.metadata import version
from pathlib import Path
import json
import platform
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = HERE / "validation"

PROBES = (
    ("finite_source", HERE / "independent/finite_replay.py",
     HERE / "independent/finite_receipt.json"),
    ("charged_projection", HERE / "independent/charged_projector.py",
     HERE / "independent/charged_receipt.json"),
    ("noether", HERE / "noether/noether_audit.py",
     HERE / "noether/noether_receipt.json"),
    ("post_birth_source", HERE / "noether/source_resummation_audit.py",
     HERE / "noether/source_resummation_receipt.json"),
    ("matrix_diagnostics", HERE / "audit/probe.py",
     HERE / "audit/receipt.json"),
    ("digit_diagrams", HERE / "audit/diagram_probe.py",
     HERE / "audit/diagram_receipt.json"),
    ("thermal_certificate", HERE / "audit/thermal_probe.py",
     HERE / "audit/thermal_receipt.json"),
    ("provenance", REPO / "scripts/verify_provenance.py", None),
    ("observer", REPO / "scripts/observer_foundations_probe.py", None),
    ("ordinal", REPO / "scripts/ordinal_succ_report_probe.py", None),
)


def execute(item):
    name, script, archived = item
    previous = json.loads(archived.read_text()) if archived else None
    relative = str(script.relative_to(REPO))
    start = time.monotonic()
    try:
        done = subprocess.run(
            [sys.executable, relative], cwd=REPO, capture_output=True,
            text=True, timeout=90,
        )
        code, stdout, stderr = done.returncode, done.stdout, done.stderr
    except subprocess.TimeoutExpired as error:
        code = "timeout_90_seconds"
        stdout = error.stdout or ""
        stderr = error.stderr or ""
        stdout = stdout.decode() if isinstance(stdout, bytes) else stdout
        stderr = stderr.decode() if isinstance(stderr, bytes) else stderr
    elapsed = time.monotonic() - start
    (OUT / (name + ".stdout")).write_text(stdout)
    (OUT / (name + ".stderr")).write_text(stderr)
    report = {
        "name": name,
        "command": ["python", relative],
        "exit_code": code,
        "seconds": round(elapsed, 3),
        "script_sha256": sha256(script.read_bytes()).hexdigest(),
        "stdout_sha256": sha256(stdout.encode()).hexdigest(),
        "stdout": name + ".stdout",
        "stderr": name + ".stderr",
    }
    if previous is not None and code == 0:
        observed = json.loads(stdout)
        report["matches_archived_json"] = observed == previous
        if isinstance(observed, dict):
            report["counts"] = observed.get(
                "exact_counts", observed.get("counts", observed.get("checks"))
            )
        # The replay record preserves output even when a float differs.
        # A changed diagnostic value is not silently promoted to an exact gate.
    return report


def main():
    OUT.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        reports = list(pool.map(execute, PROBES))
    receipt = {
        "base_commit": "64c01df4be0608e41989d6b3e8d4a0913256282a",
        "python": platform.python_version(),
        "numpy": version("numpy"),
        "mpmath": version("mpmath"),
        "runs": reports,
        "full_unittest_gate": {
            "status": "INCOMPLETE: baseline timed out after 180 seconds",
            "receipt": "baseline_receipt.json",
            "log": "baseline_gate_1.log",
        },
        "scope": (
            "Exact checks and numerical calibration have different authority. "
            "No selected asymptotic theorem or physical field law is certified."
        ),
    }
    (OUT / "replay_receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n"
    )
    for report in reports:
        print(
            report["name"], report["exit_code"],
            str(report["seconds"]) + "s",
            "archive=" + str(report.get("matches_archived_json", "n/a")),
            flush=True,
        )
    if any(report["exit_code"] != 0 for report in reports):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
