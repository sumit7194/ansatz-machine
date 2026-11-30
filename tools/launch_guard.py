#!/usr/bin/env python3
"""Launch guard (the Bridge's mechanism, 2026-11-30, after B2-5's run 2 launched while its commit chain had broken).

Refuses a launch unless, in the git tree REPO:
  (1) HEAD equals the hash given on the command line (the full hash starts with it; at least 7 hex characters);
  (2) every code file the launch runs is COMMITTED: tracked by git (an untracked file passes `git diff --quiet`, so
      tracking is checked separately), with no staged and no unstaged change (`git diff --quiet HEAD -- <paths>`).
The paths checked are the --paths given, plus every argument of the command that names an existing file in REPO, plus
the default code directories that exist in REPO (scripts/, tools/, data/nve/route1_check/air/). Arguments under a
top-level .venv* directory (virtualenv interpreters, untracked by design) are environments, not code, and are skipped.
Both checks and their result are logged (one line, appended to --log and printed), then:
    exit 0  -> launch allowed;   exit 7 -> refused (the reason is in the log line).
    python3 tools/launch_guard.py --repo R --head H [--paths a,b] [--log F] -- <command ...>
"""
import argparse
import datetime
import os
import subprocess
import sys

DEFAULT_DIRS = ["scripts", "tools", "data/nve/route1_check/air"]


def git(repo, *a):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--head", required=True)
    ap.add_argument("--paths", default="")
    ap.add_argument("--log", default="")
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd[1:] if a.cmd[:1] == ["--"] else a.cmd
    repo = os.path.abspath(a.repo)
    why = []
    full = git(repo, "rev-parse", "HEAD").stdout.strip()
    want = a.head.strip().lower()
    if len(want) < 7 or any(c not in "0123456789abcdef" for c in want):
        why.append(f"the launch hash {a.head!r} is not >= 7 hex characters")
    elif not full.startswith(want):
        why.append(f"HEAD {full[:12] or '?'} is not the launch hash {want}")
    paths = [p for p in a.paths.split(",") if p]
    for x in cmd:
        p = x if os.path.isabs(x) else os.path.join(repo, x)
        if os.path.isfile(p) and os.path.abspath(p).startswith(repo + os.sep):
            rel = os.path.relpath(os.path.abspath(p), repo)
            if rel.split(os.sep)[0].startswith(".venv"):
                continue                 # a virtualenv interpreter: an environment, untracked by design, not code
            paths.append(rel)
    files = [p for p in paths if os.path.isfile(os.path.join(repo, p))]
    missing = [p for p in paths if not os.path.exists(os.path.join(repo, p))]
    if missing:
        why.append(f"paths not found: {missing}")
    for p in files:
        if git(repo, "ls-files", "--error-unmatch", "--", p).returncode != 0:
            why.append(f"untracked: {p}")
    dirs = [d for d in DEFAULT_DIRS if os.path.isdir(os.path.join(repo, d))]
    chk = sorted(set(files)) + dirs
    d = git(repo, "diff", "--quiet", "HEAD", "--", *chk)
    if d.returncode != 0:
        changed = git(repo, "diff", "--name-only", "HEAD", "--", *chk).stdout.split()
        why.append(f"uncommitted changes: {changed}")
    for dd in dirs:                                    # untracked code files in the code directories
        u = git(repo, "ls-files", "--others", "--exclude-standard", "--", dd).stdout.split()
        u = [x for x in u if x.endswith((".py", ".sh", ".cpp", ".rs"))]
        if u:
            why.append(f"untracked code in {dd}: {u}")
    ok = not why
    line = (f"{datetime.datetime.now():%F %T} LAUNCH_GUARD {'OK' if ok else 'REFUSED'} repo {repo} HEAD {full[:12]} "
            f"launch-hash {want} files {sorted(set(files))} dirs {dirs} cmd {' '.join(cmd)}"
            + ("" if ok else f" REASONS {why}"))
    print(line, flush=True)
    if a.log:
        with open(a.log, "a") as fh:
            fh.write(line + "\n")
    sys.exit(0 if ok else 7)


if __name__ == "__main__":
    main()
