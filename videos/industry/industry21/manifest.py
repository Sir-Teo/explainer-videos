"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 21, Medical Technology"

SCENES = [
    ("s01_hook", "Hook", "Three customers"),
    ("s02_run", "Run", "1. Run it: sell the robot, or place it?"),
    ("s03_kinds", "Kinds", "2. Four businesses"),
    ("s04_approval", "Approval", "3. Two roads to market"),
    ("s05_customers", "Customers", "4. The surgeon, the hospital and the payer"),
    ("s06_base", "Base", "5. The installed base"),
    ("s07_diag", "Diag", "6. Diagnostics: the laboratory"),
    ("s08_intermission", "Intermission", "Intermission: device prices and output"),
    ("s09_boom", "Boom", "7. A new procedure: pulsed field ablation"),
    ("s10_tools", "Tools", "8. Picks and shovels"),
    ("s11_china", "China", "9. China's procurement"),
    ("s12_landscape", "Landscape", "10. The landscape, November 2026"),
    ("s13_called", "Called", "11. Called it?"),
    ("s14_outro", "Outro", "The three customers"),
]

# Chapters whose figures and names will age: the ablation boom, the tool makers' recent years, China's procurement,
# the landscape and the call. The rest (the customers, the two roads, the installed base, the laboratory) is durable.
DATED = ("s09_boom", "s10_tools", "s11_china", "s12_landscape", "s13_called")
