"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 62, The Analyst"

SCENES = [
    ("s01_hook", "Hook", "Three jobs, one craft"),
    ("s02_run", "Run", "1. Run it: forecast the quarter"),
    ("s03_jobs", "Jobs", "2. The jobs"),
    ("s04_primer", "Primer", "3. The primer"),
    ("s05_model", "Model", "4. The company model"),
    ("s06_field", "Field", "5. Primary research and alternative data"),
    ("s07_intermission", "Intermission", "Intermission: forty-seven quarters"),
    ("s08_law", "Law", "6. Expert networks and the law"),
    ("s09_incentives", "Incentives", "7. Who pays for research"),
    ("s10_scoring", "Scoring", "8. How forecasts are scored"),
    ("s11_machines", "Machines", "9. Machines, and the method"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "One craft"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s01_hook", "s07_intermission", "s12_called")
