"""A part that keeps rows on the Coverage Board can compute them on demand: later parts load the item ``board``."""
import re
from pathlib import Path


def test_every_part_with_rows_has_a_board_item():
    missing = []
    for p in Path(__file__).parents[1].glob("videos/stats/stats*/compute.py"):
        code = p.read_text()
        if "save_rows(" in code and not re.search(r'"board"\s*:', code):
            missing.append(p.parent.name)
    assert not missing, missing
