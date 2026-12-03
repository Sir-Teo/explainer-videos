"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 15, Semiconductors"

SCENES = [
    ("s01_hook", "Hook", "A question of scale"),
    ("s02_run", "Run", "1. Run it: build a fab or book a foundry"),
    ("s03_making", "Making", "2. How a chip is made"),
    ("s04_node", "Node", "3. The node"),
    ("s05_yield", "Yield", "4. Yield"),
    ("s06_fab", "Fab", "5. The fab"),
    ("s06b_people", "People", "6. The people in the fab"),
    ("s07_split", "Split", "7. Fabless and foundry"),
    ("s08_tools", "Tools", "8. The tools"),
    ("s08b_packaging", "Packaging", "9. Packaging and test"),
    ("s09_intermission", "Intermission", "Intermission: fifty years of cheaper chips"),
    ("s10_memory", "Memory", "10. Memory"),
    ("s11_trailing", "Trailing", "11. Analog, power and the trailing edge"),
    ("s11b_pricing", "Pricing", "12. Who sets the price"),
    ("s12_markets", "Markets", "13. Where the chips go"),
    ("s13_geography", "Geography", "14. Geography and the state"),
    ("s13b_subsidies", "Subsidies", "15. The subsidy race"),
    ("s14_landscape", "Landscape", "16. The landscape, November 2026"),
    ("s15_called", "Called", "17. Called it?"),
    ("s16_outro", "Outro", "The factory of factories"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s12_markets", "s13_geography", "s13b_subsidies", "s14_landscape", "s15_called")
