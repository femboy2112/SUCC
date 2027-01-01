"""Check Ascensio V donor checksums and split receipts in their pinned Git trees."""

import argparse
import base64
from collections import defaultdict
from fractions import Fraction
import gzip
from hashlib import sha256
import json
import lzma
from math import gcd, lcm, prod
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from zlib import error as ZlibError


CHECKSUM = re.compile(r"([0-9a-f]{64}) [ *](.+)")
PART = re.compile(r"(.+)\.part-([0-9]+)")
ROOT_PREFIXES = ("docs/", "observational_succ/", "research/", "tests/")
EARLY_LENGTHS = {
    1207: ("selected_holdout", r"selected_holdout ([\d,]+) bytes"),
    1209: ("native_m8", r"new native m8 ([\d,]+) bytes"),
}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def git(root, *args):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="",
               GIT_NO_REPLACE_OBJECTS="1", GIT_OPTIONAL_LOCKS="0")
    result = subprocess.run(["git", *args], cwd=root, env=env, capture_output=True, check=False)
    require(result.returncode == 0, result.stderr.decode().strip())
    return result.stdout


def blob(root, head, path):
    return git(root, "cat-file", "blob", f"{head}:{path}")


def hexdigest(content):
    return sha256(content).hexdigest()


def verify_checksums(root, head, path):
    encoded = blob(root, head, path)
    files = {}
    for index, line in enumerate(encoded.decode().splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        match = CHECKSUM.fullmatch(line)
        require(match is not None, f"{path}:{index}: malformed SHA256SUMS row")
        digest, relative = match.groups()
        require(not relative.startswith("/"), f"{path}:{index}: absolute path")
        if relative.startswith(ROOT_PREFIXES):
            name = relative
        else:
            name = posixpath.normpath(posixpath.join(posixpath.dirname(path), relative))
        require(not name.startswith("../"), f"{path}:{index}: path escapes tree")
        require(name not in files, f"{path}:{index}: duplicate target {name}")
        require(hexdigest(blob(root, head, name)) == digest, f"{path}:{index}: digest mismatch for {name}")
        files[name] = digest
    require(files, f"{path}: empty checksum file")
    return {"path": path, "manifest_sha256": hexdigest(encoded), "files": len(files)}, files


def canonical(value, newline=False):
    serialized = json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    if newline:
        serialized += "\n"
    return serialized.encode()


def restore_rd_bank(packed):
    """Expand the lossless #1224 representation from its stored exact source fields."""
    bank = packed["actual_full_bank"]
    require(bank.pop("encoding") == "rd-shared-bank-v1", "unexpected RD encoding")
    tower = [item["fields"] for item in bank["tower"]]
    overlap = bank["overlap"]["fields"]
    start, end = overlap["start"], overlap["end"]
    width, horizon, mode = bank["M"], bank["H"], bank["mode"]

    overlap["scaled"] = []
    for item in tower[:end + 1]:
        scale, remainder = divmod(overlap["D"], item["D"])
        require(remainder == 0, "RD common denominator does not cover source denominator")
        overlap["scaled"].append(scale * item["scaled"])

    bank["words"] = []
    phases, turns = [], []
    for i, item in enumerate(tower):
        denominator = item["D"]
        turn, remainder = divmod(item["scaled"], denominator)
        turns.append(turn)
        phases.append(Fraction(remainder, denominator))
        if i >= start:
            quotient, residue = divmod(width * item["scaled"], denominator)
            fields = dict(clock=item["n"], D=denominator, scaled=item["scaled"], M=width,
                          quotient=quotient, remainder=residue, residue=quotient % width)
            bank["words"].append({"type": "Word", "fields": fields})

    for row in bank["pairs"]:
        n, m = start + row["i"], start + row["j"]
        present = phases[m] - phases[n]
        descendant = phases[m + horizon] - phases[n + horizon]
        carried_turns = 16 ** horizon * (turns[m] - turns[n])
        row["carry"] = carried_turns - (turns[m + horizon] - turns[n + horizon])
        row["gap_denominators"] = [present.denominator, descendant.denominator]
        row["mode_lcm"] = lcm((mode * present).denominator, (mode * descendant).denominator)
        poles = bank["windows"][row["i"]]["fields"]["poles"]
        reused = set(row["reused"])
        witnesses = [pole["witness"] for pole in poles if pole["witness"] is not None]
        unpaid = prod(witness[0] ** witness[1] for witness in witnesses if witness[0] not in reused)
        row["required"] = unpaid // gcd(unpaid, mode)
        require(row["mode_lcm"] % row["required"] == 0, "RD required part does not divide mode LCM")
    return packed


def verify_split(root, head, pr, prefix, parts, checksummed):
    directory = str(PurePosixPath(prefix).parent)
    receipt_path = f"{directory}/RECEIPT.json"
    require(receipt_path in checksummed, f"{prefix}: receipt has no donor checksum")
    receipt = json.loads(blob(root, head, receipt_path))

    tree = git(root, "ls-tree", "-r", "--name-only", "-z", head, "--", directory)
    split_paths = sorted(path.decode() for path in tree.split(b"\0") if path.decode().startswith(prefix + ".part-"))
    require(split_paths == sorted(parts), f"{prefix}: pinned tree and intake part list differ")
    digits = [PART.fullmatch(path).group(2) for path in split_paths]
    require(digits and len({len(index) for index in digits}) == 1, f"{prefix}: mixed index widths")
    expected = [str(i).zfill(len(digits[0])) for i in range(receipt.get("parts", len(parts)))]
    require(digits == expected, f"{prefix}: part indices are not sorted and contiguous")
    require(set(split_paths) <= checksummed.keys(), f"{prefix}: a part is missing its donor checksum")

    packed = [blob(root, head, path) for path in split_paths]
    if prefix.endswith(".b64"):
        compressed = base64.b64decode(b"".join(part.strip() for part in packed), validate=True)
    else:
        compressed = b"".join(packed)
    if "gzip_bytes" in receipt:
        require(len(compressed) == receipt["gzip_bytes"], f"{prefix}: compressed length mismatch")
    if "gzip_sha256" in receipt:
        require(hexdigest(compressed) == receipt["gzip_sha256"], f"{prefix}: compressed digest mismatch")
    raw = lzma.decompress(compressed) if prefix.endswith(".xz") else gzip.decompress(compressed)
    decoded = json.loads(raw)

    if "packed_sha256" in receipt:
        require(len(raw) == receipt["packed_bytes"], f"{prefix}: packed JSON length mismatch")
        require(hexdigest(raw) == receipt["packed_sha256"], f"{prefix}: packed JSON digest mismatch")
        require(canonical(decoded) == raw, f"{prefix}: packed JSON is not canonical")
        raw = canonical(restore_rd_bank(decoded))
    else:
        require(canonical(decoded, newline=pr in {1227, 1230}) == raw, f"{prefix}: raw JSON is not canonical")

    if pr in EARLY_LENGTHS:
        key, pattern = EARLY_LENGTHS[pr]
        validation_path = f"{directory}/VALIDATION.md"
        require(validation_path in checksummed, f"{prefix}: validation has no donor checksum")
        validation = blob(root, head, validation_path).decode()
        lengths = re.findall(pattern, validation)
        require(len(lengths) == 1, f"{prefix}: expected one stated raw length")
        raw_bytes = int(lengths[0].replace(",", ""))
        raw_digest = receipt["packet_sha256"][key]
    else:
        raw_bytes = receipt["raw_bytes"]
        raw_digest = receipt.get("raw_sha256", receipt.get("sha256"))
    require(len(raw) == raw_bytes, f"{prefix}: raw length mismatch")
    require(hexdigest(raw) == raw_digest, f"{prefix}: raw digest mismatch")

    return {
        "path": prefix,
        "parts": len(parts),
        "receipt_path": receipt_path,
        "compressed_bytes": len(compressed),
        "compressed_sha256": hexdigest(compressed),
        "compressed_digest_evidence": "aggregate and checksum parts" if "gzip_sha256" in receipt else "checksum parts",
        "packed_json_sha256": receipt.get("packed_sha256"),
        "raw_bytes": raw_bytes,
        "raw_sha256": raw_digest,
    }


def audit(root, intake):
    manifests, archives = [], []
    for entry in intake["incoming"]:
        pr, base, head = entry["pr"], entry["base"], entry["head"]
        try:
            paths = git(root, "diff", "--name-only", "--no-renames", "-z", base, head, "--").decode().split("\0")
            audit_paths = {p for p in paths if p.endswith("/SHA256SUMS") or PART.fullmatch(p)}
            expected = {p for p in entry["paths"] if p.endswith("/SHA256SUMS") or PART.fullmatch(p)}
            require(audit_paths == expected, "checksums and archive part paths differ from the frozen intake")
            groups = defaultdict(list)
            checksummed = {}
            for path in sorted(audit_paths):
                match = PART.fullmatch(path)
                if match:
                    groups[match.group(1)].append(path)
                else:
                    result, targets = verify_checksums(root, head, path)
                    manifests.append({"pr": pr, "head": head, **result})
                    checksummed.update(targets)
            for prefix, parts in sorted(groups.items()):
                archives.append({"pr": pr, "head": head, **verify_split(root, head, pr, prefix, parts, checksummed)})
        except (ValueError, KeyError, IndexError, TypeError, OSError, EOFError, lzma.LZMAError, ZlibError) as error:
            raise ValueError(f"PR #{pr} at {head}: {error}") from error

    totals = {
        "manifests": len({row["path"] for row in manifests}),
        "manifest_occurrences": len(manifests),
        "checksums": sum(row["files"] for row in manifests),
        "archives": len(archives),
        "parts": sum(row["parts"] for row in archives),
        "raw_bytes": sum(row["raw_bytes"] for row in archives),
    }
    require(totals["manifests"] == intake["counts"]["manifest_paths"], "manifest inventory count mismatch")
    require(totals["parts"] == intake["counts"]["split_parts"], "split part inventory count mismatch")
    return {"totals": totals, "manifests": manifests, "archives": archives}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="checkout containing the donor Git objects")
    parser.add_argument("--intake", type=Path, help="override the checkout's frozen intake")
    parser.add_argument("--json", action="store_true", help="print verified receipt metadata as JSON")
    args = parser.parse_args()
    try:
        intake_path = args.intake or args.repo / "docs/integration/ascensio_v/intake.json"
        result = audit(args.repo, json.loads(intake_path.read_text(encoding="utf-8")))
    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, f"Ascensio V receipt verification failed: {error}\n")
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print("Verified " + ", ".join(f"{value:,} {name.replace('_', ' ')}" for name, value in result["totals"].items()))


if __name__ == "__main__":
    main()
