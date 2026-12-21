"""This repository on the day Parts 40 and 41 measured it: one commit, frozen.

The two films measure the repository that makes them (its import graph, its history, its size) and say the numbers
aloud.  Measured live, the numbers change with every commit, and a shallow clone reports a history of a few dozen
commits; so both parts read ``snapshot.json``, taken at ``REV`` from a complete clone:

    git clone --bare <url> /tmp/full.git
    python -m explainer.cs.se.snapshot /tmp/full.git          # about a minute; rewrites snapshot.json

After moving ``REV``, change what the scenes of cs40 and cs41 say (and their zh_lines.py and READMEs):
``tests/test_cs40_se.py`` checks the spoken numbers against the snapshot.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tarfile
import tempfile
from collections import defaultdict
from pathlib import Path

REV = "9ac8003892"
DATE = "2026-11-06"
FILE = Path(__file__).with_name("snapshot.json")


def load(name: str) -> dict:
    return json.loads(FILE.read_text(encoding="utf-8"))[name]


def _repo(root: Path) -> dict:
    from explainer.cs.se import repo as R
    g = R.import_graph(root=root)
    m = R.metrics(g)
    per = m.pop("per")
    by_pkg: dict = {}
    for name, v in per.items():
        d = by_pkg.setdefault(".".join(name.split(".")[:2]), {"modules": 0, "lines": 0})
        d["modules"] += 1
        d["lines"] += v["lines"]
    inst = [v["I"] for v in per.values() if v["ca"] + v["ce"]]
    m["by_package"] = dict(sorted(by_pkg.items(), key=lambda kv: -kv[1]["lines"]))
    m["instability_hist"] = [sum(1 for x in inst if min(int(x * 10), 9) == i) for i in range(10)]
    m["isolated"] = len(per) - len(inst)
    m["upward_edges"] = sorted([a, b] for a, bs in g["edges"].items() for b in bs
                               if a.startswith("explainer") and b.startswith("videos"))
    return m


def _reach(root: Path) -> tuple[dict, dict]:
    """For Part 41: the tests that a change to a module can affect, and that share over the whole library."""
    from explainer.cs.se import repo as R
    g = R.import_graph(root=root)
    rev = defaultdict(set)
    for a, bs in g["edges"].items():
        for b in bs:
            rev[b].add(a)
    tests = {m for m in g["modules"] if m.startswith("tests.")}

    def affected(m):
        seen, st = {m}, [m]
        while st:
            for y in rev[st.pop()] - seen:
                seen.add(y)
                st.append(y)
        return seen
    rows = []
    for m in ("explainer.cs.pebble.asm", "explainer.cs.dist.raft", "explainer.cs.se.kwic", "explainer.cs",
              "explainer.tts"):
        s = affected(m)
        rows.append({"module": m, "modules_affected": len(s) - 1, "tests_affected": len(s & tests)})
    share = sorted(len(affected(m) & tests) / len(tests) for m in g["modules"] if m.startswith("explainer."))
    n = len(share)
    return ({"rows": rows, "tests": len(tests), "modules": len(g["modules"])},
            {"modules": n, "tests": len(tests), "median": share[n // 2], "mean": sum(share) / n,
             "under_5pct": sum(x < 0.05 for x in share) / n,
             "hist": [sum(1 for x in share if min(int(x * 10), 9) == i) for i in range(10)]})


def take(git_dir: Path) -> dict:
    from explainer.cs.se import repo as R
    from explainer.cs.vcs import git as G
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        tree, alone = tmp / "tree", tmp / "alone.git"
        tree.mkdir()
        with subprocess.Popen(["git", "-C", str(git_dir), "archive", REV, "explainer", "videos", "tools", "tests"],
                              stdout=subprocess.PIPE) as p:
            with tarfile.open(fileobj=p.stdout, mode="r|") as t:
                t.extractall(tree, filter="data")
        # only what REV reaches, packed: its history's size, whatever has been committed since
        full = subprocess.run(["git", "-C", str(git_dir), "rev-parse", REV], capture_output=True, text=True,
                              check=True).stdout.strip()
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(alone)], check=True)
        subprocess.run(["git", "-C", str(alone), "fetch", "-q", f"file://{Path(git_dir).resolve()}",
                        f"{full}:refs/heads/main"], check=True)
        history = R.git_history(git_dir, rev=REV)
        affected, selection = _reach(tree)
        return {"rev": REV, "date": DATE, "repo": _repo(tree),
                "history": {k: history[k] for k in ("commits", "first", "last", "added", "deleted",
                                                    "files_touched", "most_touched")},
                "cochange": R.co_change(git_dir, rev=REV), "natural": R.naturalness(root=tree, tokens=400_000),
                "affected": affected, "selection": selection, "sizes": G.repo_sizes(alone),
                "delta": G.delta_history("videos/cs/SYLLABUS.md", root=alone, limit=None)}


if __name__ == "__main__":
    FILE.write_text(json.dumps(take(Path(sys.argv[1])), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {FILE}")
