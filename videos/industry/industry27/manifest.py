"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 27, Shipping and Ports"

SCENES = [
    ("s01_hook", "Hook", "Less than a dollar a pair"),
    ("s02_run", "Run", "1. Run it: thirty years as a shipowner"),
    ("s03_day", "Day", "2. A ship's day"),
    ("s04_box", "Box", "3. The box"),
    ("s05_cycle", "Cycle", "4. Fortune and ruin"),
    ("s06_liner", "Liner", "5. Liners and the lessors"),
    ("s07_intermission", "Intermission", "Intermission: freight, oil and imports"),
    ("s08_choke", "Choke", "6. Chokepoints"),
    ("s09_tanker", "Tanker", "7. Tankers and tramps"),
    ("s10_ports", "Ports", "8. Ports, forwarders and flags"),
    ("s11_landscape", "Landscape", "9. The landscape, November 2026"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "Nearly free, and never safe"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s08_choke", "s09_tanker", "s11_landscape", "s12_called")
