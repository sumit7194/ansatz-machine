#!/usr/bin/env python3
"""Addendum B2-7: measure the PEAK resident memory of each lane's whole process tree (the lane loop and every
descendant: segment runner, cover workers, CAPD drivers, verdict stages), by sampling `ps` every INTERVAL seconds.
Read-only; it signals nothing. Writes one line per lane per new peak, and a final summary when every lane has exited.
    python3 rss_sampler.py OUTLOG INTERVAL NAME=PID [NAME=PID ...]"""
import subprocess
import sys
import time

out, interval = sys.argv[1], float(sys.argv[2])
lanes = dict(a.split("=") for a in sys.argv[3:])
peak = {n: 0 for n in lanes}


def table():
    rows = subprocess.run(["ps", "-A", "-o", "pid=,ppid=,rss="], capture_output=True, text=True).stdout.split("\n")
    kids, rss = {}, {}
    for r in rows:
        f = r.split()
        if len(f) == 3:
            p, pp, k = int(f[0]), int(f[1]), int(f[2])
            kids.setdefault(pp, []).append(p)
            rss[p] = k
    return kids, rss


def tree_rss(root, kids, rss):
    if root not in rss:
        return None
    tot, stack = 0, [root]
    while stack:
        p = stack.pop()
        tot += rss.get(p, 0)
        stack += kids.get(p, [])
    return tot


with open(out, "a") as fh:
    fh.write(f"{time.strftime('%F %T')} start {lanes} every {interval} s (rss in KiB, whole tree)\n")
    while True:
        kids, rss = table()
        alive = 0
        for n, p in lanes.items():
            t = tree_rss(int(p), kids, rss)
            if t is None:
                continue
            alive += 1
            if t > peak[n]:
                peak[n] = t
                fh.write(f"{time.strftime('%F %T')} {n} new peak {t / 1024:.1f} MiB\n")
                fh.flush()
        if not alive:
            break
        time.sleep(interval)
    fh.write(f"{time.strftime('%F %T')} RSS_SAMPLER_DONE peaks MiB: "
             + ", ".join(f"{n} {v / 1024:.1f}" for n, v in peak.items()) + "\n")
