"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 63, Due Diligence"

SCENES = [
    ("s01_hook", "Hook", "The data room"),
    ("s02_deck", "Deck", "1. Run it: the seller's deck"),
    ("s03_true", "MustBeTrue", "2. What must be true"),
    ("s04_market", "Market", "3. The market"),
    ("s05_customers", "Customers", "4. Customers"),
    ("s06_economics", "Economics", "5. Competitors and unit economics"),
    ("s07_intermission", "Intermission", "Intermission: six weeks"),
    ("s08_qoe", "Earnings", "6. Quality of earnings"),
    ("s09_debt", "Debt", "7. The model and the debt"),
    ("s10_risks", "Risks", "8. Risks"),
    ("s11_memo", "Memo", "9. The memo"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "What must be true"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s04_market", "s06_economics", "s12_called")
