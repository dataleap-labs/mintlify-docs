"""Check that every evidence line in a saved verdict exists at its commit.

Usage: python3 check_verdict.py <product repo> <verdict.json>
"""

import json
import subprocess
import sys


def line_count(repo, commit, path):
    shown = subprocess.run(
        ["git", "-C", repo, "show", f"{commit}:{path}"], capture_output=True
    )
    return len(shown.stdout.splitlines()) if shown.returncode == 0 else None


def main(repo, verdict_path):
    with open(verdict_path, encoding="utf-8") as file:
        verdict = json.load(file)
    commit, counts, bad = verdict["commit"], {}, []
    rows = [(row["id"], row["evidence"]) for row in verdict["claims"]]
    rows += [(f"gap {n}", gap["evidence"]) for n, gap in enumerate(verdict["gaps"], 1)]
    checked = 0
    for row_id, evidence in rows:
        for entry in evidence:
            checked += 1
            path, _, line = entry.rpartition(":")
            if not path or not line.isdigit():
                bad.append(f"{row_id}: {entry} is not path:line")
                continue
            if path not in counts:
                counts[path] = line_count(repo, commit, path)
            if counts[path] is None:
                bad.append(f"{row_id}: {path} does not exist at {commit[:9]}")
            elif not 1 <= int(line) <= counts[path]:
                bad.append(f"{row_id}: {entry} is past line {counts[path]}")
    print("\n".join(bad) if bad else f"ok: {checked} evidence lines")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
