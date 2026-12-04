"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 45, Insurance"

SCENES = [
    ("s01_hook", "Hook", "A coffee shop and a float"),
    ("s02_run", "Run", "1. Run it: hold your price"),
    ("s03_pool", "Pool", "2. Pooling: why insurance works"),
    ("s04_price", "Price", "3. Pricing: frequency, severity and selection"),
    ("s05_reserves", "Reserves", "4. Reserves: a forecast on the balance sheet"),
    ("s06_float", "Float", "5. The combined ratio and the float"),
    ("s07_intermission", "Intermission", "Intermission: insurance in the economy"),
    ("s08_cycle", "Cycle", "6. The underwriting cycle"),
    ("s09_cat", "Cat", "7. Catastrophe and reinsurance"),
    ("s10_life", "Life", "8. Life insurance: a balance-sheet business"),
    ("s11_landscape", "Landscape", "9. The landscape, November 2026"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "Paid first, paying later"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s01_hook", "s07_intermission", "s08_cycle", "s11_landscape", "s12_called")
