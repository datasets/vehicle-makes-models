"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
S = lambda name, desc: F(name, "string", desc)
pkg = {
    "name": "vehicle-makes-models",
    "title": "Vehicle Makes and Models (NHTSA vPIC)",
    "description": "More than three in four of the 12,500 vehicle makes in the US government's vehicle database are registered for trailers; fewer than 200 are registered for passenger cars. Every make in NHTSA's vPIC database with its vehicle types, and the models vPIC lists for passenger-car, SUV and minivan, and truck makes, for car forms, VIN tools and lookups.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "car makes and models list", "vehicle make model database", "NHTSA vPIC", "car brands list CSV",
        "vehicle models by manufacturer", "car make model dropdown data", "VIN decoder makes", "US vehicle manufacturers",
        "truck makes list", "trailer manufacturers", "motorcycle makes list", "vehicle product information catalog",
    ],
    "licenses": [{"name": "US-PD", "title": "Public domain in the United States: work of the National Highway Traffic Safety Administration, 17 U.S.C. 105",
                  "path": "https://www.law.cornell.edu/uscode/text/17/105"}],
    "sources": [{"title": "NHTSA, Product Information Catalog and Vehicle Listing (vPIC) API", "path": "https://vpic.nhtsa.dot.gov/api/"}],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 75,
               "gate": {"resources": {"makes": {"key": ["make_id"], "maxKeyLoss": 0.01, "minRows": 12000},
                                      "make-vehicle-types": {"key": ["make_id", "vehicle_type"], "maxKeyLoss": 0.01, "minRows": 12000},
                                      "models": {"key": ["model_id", "vehicle_type"], "maxKeyLoss": 0.01, "minRows": 3500}}}},
    "resources": [
        {"path": "data/makes.csv", "name": "makes", "title": "Every make in vPIC, with the vehicle types registered for it", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("make_id", "integer", "vPIC make id."), S("make_name", "Make, as vPIC lists it (upper case)."),
                               S("vehicle_types", "Vehicle types registered for the make, separated by '; ' (blank if none).")], "primaryKey": ["make_id"]}},
        {"path": "data/make-vehicle-types.csv", "name": "make-vehicle-types", "title": "Makes by vehicle type, one row per make and type", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("make_id", "integer", "vPIC make id."), S("make_name", "Make."),
                               S("vehicle_type", "Vehicle type: Passenger Car, Multipurpose Passenger Vehicle (MPV) (SUVs, minivans), Truck, Bus, Trailer, Motorcycle, Low Speed Vehicle (LSV), Incomplete Vehicle or Off-Road Vehicle.")],
                    "primaryKey": ["make_id", "vehicle_type"]}},
        {"path": "data/models.csv", "name": "models", "title": "Models of passenger-car, MPV and truck makes, by vehicle type", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("make_id", "integer", "vPIC make id."), S("make_name", "Make."), F("model_id", "integer", "vPIC model id."),
                               S("model_name", "Model, as the manufacturer names it (some list trims or engine versions as separate models)."),
                               S("vehicle_type", "Vehicle type the model is listed under (a model can appear under more than one).")],
                    "primaryKey": ["model_id", "vehicle_type"]}},
        {"path": "data/vehicle-types.csv", "name": "vehicle-types", "title": "Number of makes by vehicle type", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [S("vehicle_type", "Vehicle type."), F("makes", "integer", "Makes registered for the type."),
                               F("share_of_makes_pct", "number", "Share of all makes in vPIC, %.")], "primaryKey": ["vehicle_type"]}},
    ],
    "views": [{
        "name": "makes-by-type",
        "title": "Three in four vehicle makes in NHTSA's database are trailer makers; fewer than 200 make cars",
        "description": "Number of makes in NHTSA's vPIC database registered for each vehicle type. A make can be registered for more than one type.",
        "resourceName": "vehicle-types",
        "specType": "plot",
        "spec": {
            "height": 300, "marginLeft": 250,
            "x": {"label": "Makes registered", "tickFormat": "~s"},
            "y": {"label": None},
            "marks": [{"type": "barX", "x": "makes", "y": "vehicle_type", "fill": "#1d4ed8", "sort": "makes"}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
