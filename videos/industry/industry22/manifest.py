"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 22, Consumer Goods"

SCENES = [
    ("s01_hook", "Hook", "Double"),
    ("s02_run", "Run", "1. Run it: cut the advertising?"),
    ("s03_brand", "Brand", "2. What a brand is worth"),
    ("s04_ads", "Ads", "3. Advertising"),
    ("s05_shelf", "Shelf", "4. The shelf and the buyer"),
    ("s06_bottler", "Bottler", "5. Concentrate and bottlers"),
    ("s07_pricing", "Pricing", "6. Pricing power, tested"),
    ("s08_intermission", "Intermission", "Intermission: prices on the shelf"),
    ("s09_tobacco", "Tobacco", "7. Tobacco: price against volume"),
    ("s10_growth", "Growth", "8. Where growth comes from"),
    ("s11_landscape", "Landscape", "9. The landscape, November 2026"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "Double, for a hundred years"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3): tobacco's latest year, the latest growth, the landscape and
# the call. The rest (the brand's dollar, advertising, the shelf, the bottlers, pricing power) is durable.
DATED = ("s09_tobacco", "s10_growth", "s11_landscape", "s12_called")
