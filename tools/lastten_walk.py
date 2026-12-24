#!/usr/bin/env python
"""Look a film of *The Last Ten Minutes* over without rendering it: a still at every bookmark and line end, on contact sheets.

    python tools/lastten_walk.py gimli [--lang zh] [--scenes Hook Warning]     # renders/walk/lastten/<film>_<lang>_<Scene>.jpg
    python tools/lastten_walk.py gimli --table                                  # write narration_zh.json from zh_lines.py
"""

import argparse
import importlib
import json
import math
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from explainer.paths import video_dir, video_package  # noqa: E402


def walk(film: str, lang: str, module: str, cls: str) -> str:
    from PIL import Image
    work = ROOT / "renders" / "walk" / "lastten"
    stills = work / f"{film}_{lang}_{cls}"
    shutil.rmtree(stills, ignore_errors=True)
    env = dict(os.environ, EXPLAINER_LANG=lang, EXPLAINER_VIDEO=film, EXPLAINER_WALK_STILLS=str(stills), PYTHONPATH=str(ROOT), PYTHONWARNINGS="ignore",
               NUMBA_NUM_THREADS="1", OMP_NUM_THREADS="1")
    cmd = [sys.executable, "-m", "manim", "render", "-ql", "-s", "--media_dir", str(work / "media" / f"{lang}_{cls}"), "--progress_bar", "none",
           str(video_dir(film) / f"{module}.py"), cls]
    p = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    pics = sorted(stills.glob("*.png"))
    if pics:
        ims = [Image.open(q) for q in pics]
        w, h = ims[0].size
        sheet = Image.new("RGB", (w * 3, h * math.ceil(len(ims) / 3)))
        for k, im in enumerate(ims):
            sheet.paste(im, (k % 3 * w, k // 3 * h))
        sheet.resize((sheet.width * 3 // 4, sheet.height * 3 // 4), Image.LANCZOS).save(work / f"{film}_{lang}_{cls}.jpg", quality=88)
    return f"{cls}: {len(pics)} stills" + ("" if p.returncode == 0 else "  FAILED\n" + (p.stdout + p.stderr)[-1800:])


def write_table(film: str) -> int:
    """narration_zh.json from the film's zh_lines.py; returns how many lines are missing or have the wrong bookmarks."""
    from explainer import lang
    from explainer.zh_templates import Translator, sources, table
    from tools.translate_narration import problems
    names, tr, bad = table(film), Translator(film), 0
    out = {"title": names["TITLE"], "chapters": names["CHAPTERS"], "lines": {}}
    for x in sources(film):
        en = " ".join(x["en"].split())
        zh = tr(en) or ""
        wrong = problems(en, zh, "zh")
        if wrong:
            bad += 1
            print(f"{x['scene']}: {'; '.join(wrong)}: {en[:90]}")
        out["lines"][lang.key(x["en"])] = {"scene": x["scene"], "en": en, "zh": zh}
    (video_dir(film) / "narration_zh.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"{len(out['lines'])} lines, {bad} with problems")
    return bad


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("film")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--scenes", nargs="*")
    ap.add_argument("-j", type=int, default=4)
    ap.add_argument("--table", action="store_true", help="write narration_zh.json from zh_lines.py")
    a = ap.parse_args()
    if a.table:
        sys.exit(bool(write_table(a.film)))
    scenes = [s for s in importlib.import_module(f"{video_package(a.film)}.manifest").SCENES if not a.scenes or s[1] in a.scenes]
    with ThreadPoolExecutor(a.j) as pool:
        out = list(pool.map(lambda s: walk(a.film, a.lang, s[0], s[1]), scenes))
    print("\n".join(out))
    sys.exit(any("FAILED" in o for o in out))
