"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 49, The Toll Collectors"

SCENES = [
    ("s01_hook", "Hook", "Twelve dollars a book"),
    ("s02_run", "Run", "1. Run it: raise the price of a data feed"),
    ("s03_exchanges", "Exchanges", "2. Exchanges"),
    ("s04_clearing", "Clearing", "3. Clearing: the counterparty in the middle"),
    ("s05_data", "Data", "4. Market data: the feed nobody can trade without"),
    ("s06_index", "Index", "5. Index providers: a list, licensed"),
    ("s07_intermission", "Intermission", "Intermission: a century of Moody's yields"),
    ("s08_ratings", "Ratings", "6. Rating agencies"),
    ("s09_bureaus", "Bureaus", "7. Credit bureaus and scores"),
    ("s10_custody", "Custody", "8. Custody, and why the moats hold"),
    ("s11_landscape", "Landscape", "9. The landscape, December 2026"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "A fee every time money moves"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s11_landscape", "s12_called")
