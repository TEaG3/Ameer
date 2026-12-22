#!/usr/bin/env python3
"""Validate Ameer public compatibility metadata (no device activation code)."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ALLOWED_STATUSES = {
    "upstream-claimed", "alpha-experimental", "research-only",
    "private-claim-unverified", "untested",
    "unsupported-by-current-evidence", "outside-ameer-claimed-range", "unknown",
}
VERSION_RE = re.compile(r"^\d{1,2}\.\d{2}$")


def version_number(value: str) -> int:
    if not isinstance(value, str) or not VERSION_RE.fullmatch(value):
        raise ValueError(f"invalid firmware version: {value!r}; expected NN.NN")
    major, minor = value.split(".")
    return int(major) * 10000 + int(minor)


def _https_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def validate_registry(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["registry root must be a JSON object"]
    if data.get("schemaVersion") != 3:
        errors.append("schemaVersion must be 3")
    policy = data.get("policy")
    if not isinstance(policy, dict) or policy.get("activationAvailableInAmeer") is not False:
        errors.append("policy.activationAvailableInAmeer must be false")
    consoles = data.get("consoles")
    if not isinstance(consoles, dict):
        return errors + ["consoles must be an object"]

    for console in ("PS4", "PS5"):
        records = consoles.get(console)
        if not isinstance(records, list) or not records:
            errors.append(f"{console} must contain at least one record")
            continue
        seen_exact: set[str] = set()
        for index, item in enumerate(records):
            label = f"{console}[{index}]"
            if not isinstance(item, dict):
                errors.append(f"{label} must be an object")
                continue
            if item.get("status") not in ALLOWED_STATUSES:
                errors.append(f"{label}: unknown status {item.get('status')!r}")
            if item.get("activationAvailable") is True:
                errors.append(f"{label}: activationAvailable must remain false")
            if item.get("testedByAmeer") is True:
                proof = item.get("testEvidence")
                if not isinstance(proof, list) or not proof or not all(_https_url(x) for x in proof):
                    errors.append(f"{label}: testedByAmeer requires HTTPS testEvidence")
            exact = item.get("exact", [])
            if not isinstance(exact, list):
                errors.append(f"{label}: exact must be a list")
                exact = []
            for version in exact:
                try:
                    version_number(version)
                    if version in seen_exact:
                        errors.append(f"{label}: duplicate exact version {version}")
                    seen_exact.add(version)
                except ValueError as exc:
                    errors.append(f"{label}: {exc}")
            bounds = item.get("range")
            if bounds is not None:
                if not isinstance(bounds, dict) or "min" not in bounds:
                    errors.append(f"{label}: range must include min")
                else:
                    try:
                        low = version_number(bounds["min"])
                        high = version_number(bounds["max"]) if bounds.get("max") is not None else None
                        if high is not None and low > high:
                            errors.append(f"{label}: range minimum exceeds maximum")
                    except ValueError as exc:
                        errors.append(f"{label}: {exc}")
            evidence = item.get("evidence", [])
            if not isinstance(evidence, list) or not all(_https_url(url) for url in evidence):
                errors.append(f"{label}: evidence must be a list of HTTPS URLs")
    return errors


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("portal/data/compatibility.json")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
        return 2
    errors = validate_registry(data)
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1
    print(f"Compatibility registry validation passed: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
