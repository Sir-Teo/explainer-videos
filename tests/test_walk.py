"""The walker's workers: a scene whose process is killed is tried again alone, then reported, and holds nothing up."""

from __future__ import annotations

import os
import signal
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import walk  # noqa: E402


def test_a_killed_scene_is_reported(monkeypatch, tmp_path):
    def job(j):
        with open(tmp_path / j[2], "a") as f:
            f.write("x")
        if j[2] == "Dies" or (j[2] == "Second" and (tmp_path / "Second").read_text() == "x"):
            os.kill(os.getpid(), signal.SIGKILL)
        return {"film": j[0], "scene": j[2], "faults": []}

    monkeypatch.setattr(walk, "scene_job", job)
    jobs = [("f", "m", c, 5) for c in ("A", "Dies", "Second", "B", "C")]
    got = {j[2]: g["faults"] for j, g in walk.workers(jobs, 2, 5)}
    assert set(got) == {"A", "Dies", "Second", "B", "C"}
    assert got["Dies"][0][0] == "crash" and "killed" in got["Dies"][0][1]
    assert not any(got[c] for c in ("A", "Second", "B", "C"))
    assert (tmp_path / "Dies").read_text() == "xx"
