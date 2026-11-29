"""Which verify batteries name a data path that a FRESH tree lacks (gitignored or untracked)? Follows local imports
(scripts/<mod>.py) transitively. Prints IGNORED / ABSENT / TEMPLATE rows (templates: f-string paths, judged by glob)."""
import glob
import os
import re
import subprocess
import sys

T = sys.argv[1]
os.chdir(T)
vs = open("verify.sh").read()
batts = sorted(set(re.findall(r"scripts/[A-Za-z0-9_]+\.py", vs)))
tracked = set(subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split("\n"))
PATH = re.compile(r"""['"]?((?:data|results|cache)/[A-Za-z0-9_./{}\-]+)""")
IMP = re.compile(r"^\s*(?:import|from)\s+([A-Za-z0-9_]+)", re.M)


def closure(f, seen):
    if f in seen or not os.path.exists(f):
        return
    seen.add(f)
    for m in IMP.findall(open(f, errors="ignore").read()):
        closure(f"scripts/{m}.py", seen)


rows = set()
for b in batts:
    seen = set()
    closure(b, seen)
    for f in seen:
        for p in PATH.findall(open(f, errors="ignore").read()):
            p = p.rstrip(".")
            if "{" in p:
                pat = re.sub(r"\{[^}]*\}", "*", p)
                hits = glob.glob(pat)
                trk = [h for h in hits if h in tracked]
                if not trk:
                    rows.add(("TEMPLATE-no-tracked-match", b, f, p))
                continue
            if p in tracked or os.path.isdir(p) or any(t.startswith(p.rstrip("/") + "/") for t in tracked):
                continue
            ign = subprocess.run(["git", "check-ignore", "-q", p]).returncode == 0
            rows.add(("IGNORED" if ign else "ABSENT", b, f, p))
for r in sorted(rows):
    print(*r)
print(f"# {len(batts)} batteries scanned")
