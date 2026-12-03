"""The computed score of Industry, Built (explainer/industry/score.py)."""

import numpy as np

from explainer.industry import score


def test_levels_and_peaks():
    for y, target in ((score.theme(), score.THEME_LUFS), (score.close(), score.THEME_LUFS),
                      (score.sting(3), score.STING_LUFS), (score.sting(13, called=True), score.STING_LUFS),
                      (score.bed(6.0), score.BED_LUFS)):
        assert y.ndim == 2 and y.shape[1] == 2
        assert abs(score._lufs(y.astype(float)) - target) < 0.05
        assert np.max(np.abs(y)) < 0.5            # far below full scale: the narration is the loud part
        assert np.all(np.abs(y[:10]) < 1e-3)      # every clip fades in: no click


def test_deterministic_and_chapters_differ():
    assert np.array_equal(score.sting(1), score.sting(1))
    assert not np.array_equal(score.sting(1), score.sting(2))
    assert not np.array_equal(score.sting(1), score.sting(1, called=True))


def test_cues_follow_the_timeline(tmp_path):
    timeline = [
        {"cls": "Hook", "chapter": "A question of load", "start": 0.0, "duration": 30.0,
         "lines": [{"start": 0.0, "duration": 30.0}]},
        {"cls": "Run", "chapter": "1. Run it: a gas plant", "start": 30.0, "duration": 40.0,
         "lines": [{"start": 0.2, "duration": 3.0}, {"start": 3.5, "duration": 20.0}, {"start": 30.0, "duration": 9.0}]},
        {"cls": "Called", "chapter": "13. Called it?", "start": 70.0, "duration": 20.0,
         "lines": [{"start": 0.0, "duration": 19.0}]},
        {"cls": "Outro", "chapter": "Power, priced", "start": 90.0, "duration": 20.0,
         "lines": [{"start": 0.0, "duration": 19.0}]},
    ]
    out = score.cues(timeline, tmp_path)
    names = [c["label"] for c in out]
    assert names[0] == "score: theme" and names[-1] == "score: close"
    assert "score: sting1" in names and "score: sting_called" in names
    beds = [c for c in out if c["label"].startswith("score: bed")]
    assert len(beds) == 1 and abs(beds[0]["start"] - (30.0 + 23.5 + score.BED_EDGE)) < 1e-9
    assert all(c["underscore"] for c in out)
    from explainer.music.monochord.audio import Clip
    assert Clip.read(out[0]["path"]).channels == 2


def test_build_finds_the_score():
    import importlib.util
    import sys
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("build_tool", Path(__file__).resolve().parents[2] / "tools" / "build.py")
    build = importlib.util.module_from_spec(spec)
    sys.modules["build_tool"] = build
    spec.loader.exec_module(build)
    assert build.series_score("industry13") is score
