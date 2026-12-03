"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 30, Telecoms"

SCENES = [
    ("s01_hook", "Hook", "The pipe and what runs through it"),
    ("s02_run", "Run", "1. Run it: bid for spectrum"),
    ("s03_sub", "Sub", "2. A subscriber"),
    ("s04_net", "Net", "3. The network"),
    ("s05_spectrum", "Spectrum", "4. Invisible land"),
    ("s06_towers", "Towers", "5. The landlord of the air"),
    ("s07_intermission", "Intermission", "Intermission: cheaper calls, fewer people"),
    ("s08_three", "Three", "6. Three networks"),
    ("s09_home", "Home", "7. The wire to the home"),
    ("s10_over", "Over", "8. What runs over the pipe"),
    ("s11_landscape", "Landscape", "9. The landscape, November 2026"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "Essential, costly, alike"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s05_spectrum", "s09_home", "s11_landscape", "s12_called")
