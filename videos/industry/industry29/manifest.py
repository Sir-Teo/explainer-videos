"""Scene order for the final cut: (module, Scene class, chapter title)."""

TITLE = "Industry, Built: Part 29, Rail, Trucks and Parcels"

SCENES = [
    ("s01_hook", "Hook", "The lowest earnings of any mode"),
    ("s02_run", "Run", "1. Run it: price a lane"),
    ("s03_unit", "Unit", "2. A mile, a hundredweight, a parcel"),
    ("s04_rail", "Rail", "3. The railway: a road you own"),
    ("s05_trucks", "Trucks", "4. Half a million trucking firms"),
    ("s06_ltl", "Ltl", "5. Less than a truckload"),
    ("s07_intermission", "Intermission", "Intermission: freight in four pictures"),
    ("s08_parcels", "Parcels", "6. The parcel networks"),
    ("s09_door", "Door", "7. The last mile"),
    ("s10_driverless", "Driverless", "8. The truck without a driver"),
    ("s11_landscape", "Landscape", "9. The landscape, November 2026"),
    ("s12_called", "Called", "10. Called it?"),
    ("s13_outro", "Outro", "Who owns the road"),
]

# Chapters re-rendered at a yearly refresh (SYLLABUS §1.3); the rest are durable.
DATED = ("s10_driverless", "s11_landscape", "s12_called")
