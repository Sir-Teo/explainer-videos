"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 32, E-commerce"

SCENES = [
    ("s01_hook", "Hook", "Day 1"),
    ("s02_run", "Run", "1. Run it: a marketplace for a year"),
    ("s03_models", "Models", "2. Shop or marketplace"),
    ("s04_dollar", "Dollar", "3. A seller's dollar"),
    ("s05_fulfil", "Fulfil", "4. Getting it there"),
    ("s06_ads", "Ads", "5. The shop that sells ads"),
    ("s07_intermission", "Intermission", "Intermission: the screen, the shed and the van"),
    ("s08_cloud", "Cloud", "6. The subscription and the cloud"),
    ("s09_world", "World", "7. Made in China, sold everywhere"),
    ("s10_direct", "Direct", "8. Buying customers"),
    ("s11_landscape", "Landscape", "9. The landscape, November 2026"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "A shop, a toll road and an ad business"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s04_dollar", "s06_ads", "s07_intermission", "s09_world", "s11_landscape", "s12_called")
