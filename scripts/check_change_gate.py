#!/usr/bin/env python3
"""Fail when guarded code changes without council and approval records."""
import argparse, json, subprocess, sys
from pathlib import Path

def changed_files(base, head):
    out = subprocess.check_output(
        ["git", "diff", "--name-only", f"{base}...{head}"], text=True
    )
    return [line.strip() for line in out.splitlines() if line.strip()]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    args = parser.parse_args()
    config = json.loads(Path(".change-gate.json").read_text())
    files = changed_files(args.base, args.head)
    def guarded(path):
        return (
            path in config["guarded_files"]
            or any(path.startswith(p) for p in config["guarded_path_prefixes"])
            or any(path.endswith(s) for s in config["guarded_suffixes"])
        )
    def record(path, prefix):
        return path.startswith(prefix) and Path(path).name not in config["ignored_names"]
    guarded_files = [f for f in files if guarded(f)]
    if not guarded_files:
        print("Change gate: no guarded files changed.")
        return 0
    council = [f for f in files if record(f, config["council_prefix"])]
    approvals = [f for f in files if record(f, config["approval_prefix"])]
    missing = []
    if not council:
        missing.append("a council report under docs/council/")
    if not approvals:
        missing.append("an approval record under docs/approvals/")
    if missing:
        print("Change gate failed. Guarded files changed:")
        for f in guarded_files:
            print(f"  - {f}")
        print("Missing: " + " and ".join(missing))
        print("See AGENTS.md. Pure verified bug fixes still need the records unless the owner changes .change-gate.json.")
        return 1
    print("Change gate passed.")
    print("Council:", ", ".join(council))
    print("Approvals:", ", ".join(approvals))
    return 0

if __name__ == "__main__":
    sys.exit(main())
