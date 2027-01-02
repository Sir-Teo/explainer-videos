"""A storyboard, a recap or a wait may be timed by words of the narration: the narration must still say them."""
import ast
import re
import pathlib

import pytest

from explainer.voiceover import find_words

ROOT = pathlib.Path(__file__).resolve().parents[1] / "videos"
CALLS = {"storyboard": 2, "meanwhile": 2, "under": 3, "beside": 3}


def strings(node):
    return [x.value for x in ast.walk(node) if isinstance(x, ast.Constant) and isinstance(x.value, str)]


def literal(node):
    """A mark or a list of marks written out in the source; anything computed is left to the walk."""
    items = node.elts if isinstance(node, (ast.List, ast.Tuple)) else [node]
    return [x.value for x in items if isinstance(x, ast.Constant) and isinstance(x.value, str)]


def missing(path):
    for beat in ast.walk(ast.parse(path.read_text(encoding="utf8"))):
        if not isinstance(beat, ast.With):
            continue
        call = beat.items[0].context_expr
        if not (isinstance(call, ast.Call) and getattr(call.func, "attr", "") == "voiceover" and call.args
                and isinstance(call.args[0], ast.Constant)):
            continue
        text = call.args[0].value
        names = set(re.findall(r"mark=['\"](\w+)['\"]", text))
        said = re.sub(r"<[^>]+>", " ", text).split()
        for c in (n for b in beat.body for n in ast.walk(b) if isinstance(n, ast.Call)):
            at = CALLS.get(getattr(c.func, "attr", ""))
            given = [k.value for k in c.keywords if k.arg in ("marks", "until")]
            if at is not None and len(c.args) > at:
                given.append(c.args[at])
            for mark in (m for g in given for m in literal(g)):
                if mark in names or all(x in names for x in mark):
                    continue
                try:
                    find_words(mark, said)
                except ValueError:
                    yield f"{path.parent.name}/{path.name}:{c.lineno}: {mark!r}"


@pytest.mark.parametrize("series", ["cs", "stats", "psychology", "economics"])
def test_the_narration_says_every_mark(series):
    bad = [m for p in sorted((ROOT / series).glob("*/s[0-9]*.py")) for m in missing(p)]
    assert not bad, "\n".join(bad)
