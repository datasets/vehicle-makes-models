# Fact check: vehicle-makes-models

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks against `archive/`: 12,491 makes (vpic-all-makes.csv); make-type pairs: Trailer 9,657, Motorcycle 1,722, Low Speed Vehicle 536, Truck 208, Passenger Car 195, Bus 133, Incomplete Vehicle 125, MPV 111, Off-Road Vehicle 28; 9,585 makes registered for trailers only; 124 makes with no type; models 4,092 model-type rows (3,654 model ids); BMW 142 passenger-car models.

Claims not in the data: the licence (US federal work, public domain).
