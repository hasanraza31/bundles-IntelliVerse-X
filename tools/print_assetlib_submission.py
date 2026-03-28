"""
Print Godot Asset Library–useful values: current Git commit SHA and SHA256 of git-archive ZIP.

Run from repo root: python tools/print_assetlib_submission.py
Requires: Git repository with at least one commit.
"""
from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _run_git(*args: str) -> str:
    r = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if r.returncode != 0:
        return ""
    return (r.stdout or "").strip()


def main() -> None:
    if not (ROOT / ".git").is_dir():
        print("No .git directory. Run: git init && git add . && git commit -m \"Initial\"", file=sys.stderr)
        sys.exit(1)

    sha = _run_git("rev-parse", "HEAD")
    if not sha:
        print("Could not read HEAD. Make at least one commit.", file=sys.stderr)
        sys.exit(1)

    print("Download commit (paste into Asset Library):")
    print(sha)
    print()
    print("Example GitHub source archive URL pattern:")
    print("  https://github.com/<USER>/<REPO>/archive/<COMMIT>.zip")
    print()

    with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as tmp:
        tmp_path = Path(tmp.name)
    try:
        r = subprocess.run(
            ["git", "archive", "--format=zip", "-o", str(tmp_path), "HEAD"],
            cwd=ROOT,
            capture_output=True,
        )
        if r.returncode != 0:
            print("git archive failed; commit SHA above is still valid for the form.", file=sys.stderr)
            sys.exit(0)

        h = hashlib.sha256()
        with tmp_path.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                h.update(chunk)
        print("SHA256 of git-archive ZIP (for your records / verification):")
        print(h.hexdigest())
    finally:
        tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
