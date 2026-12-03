"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 56, The Energy Transition"

SCENES = [
    ("s01_hook", "Hook", "Twenty-two doublings"),
    ("s02_run", "Run", "1. Run it: buy a technology down its curve"),
    ("s03_curves", "Curves", "2. Learning curves, measured"),
    ("s04_capital", "Capital", "3. The cost of capital"),
    ("s05_solar", "Solar", "4. Solar's chain"),
    ("s06_wind", "Wind", "5. Wind, and the grid's equipment"),
    ("s07_intermission", "Intermission", "Intermission: where the panels went"),
    ("s08_batteries", "Batteries", "6. Batteries and cars"),
    ("s09_system", "System", "7. The system"),
    ("s10_hard", "Hard", "8. Hard cases: hydrogen and nuclear"),
    ("s11_landscape", "Landscape", "9. Policy and the landscape, December 2026"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "Rebuilding the machine"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s05_solar", "s06_wind", "s11_landscape", "s12_called")
