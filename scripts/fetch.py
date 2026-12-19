"""Download from NHTSA's vPIC API into archive/:
- vpic-all-makes.csv: every make in vPIC;
- vpic-make-types.csv: the makes registered for each vehicle type (passenger car, MPV, truck, bus, trailer, ...);
- vpic-models.csv: every model of each passenger-car, MPV and truck make, by vehicle type.

About 520 small requests, one every 0.4 seconds (under ten minutes).

    python3 scripts/fetch.py
"""
import csv, io, json, pathlib, time, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://vpic.nhtsa.dot.gov/api/vehicles"
MODEL_TYPES = {"Passenger Car", "Multipurpose Passenger Vehicle (MPV)", "Truck"}


def get(path):
    for attempt in range(4):
        try:
            time.sleep(0.4)
            req = urllib.request.Request(f"{API}/{path}", headers={"User-Agent": "datahub.io data bot"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode("utf-8")
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def write(name, rows):
    with open(ROOT / "archive" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    allm = json.loads(get("GetAllMakes?format=json"))["Results"]
    if len(allm) < 10000:
        raise SystemExit(f"only {len(allm)} makes")
    write("vpic-all-makes.csv", [{"make_id": m["Make_ID"], "make_name": m["Make_Name"].strip()} for m in allm])
    types = [t["Name"] for t in json.loads(get("GetVehicleVariableValuesList/Vehicle%20Type?format=json"))["Results"]]
    if not MODEL_TYPES <= set(types):
        raise SystemExit(f"vehicle types changed: {types}")
    makes = []
    for t in types:
        res = json.loads(get(f"GetMakesForVehicleType/{urllib.parse.quote(t)}?format=json"))["Results"]
        for m in res:
            if m["VehicleTypeName"] != t:
                raise SystemExit(f"unexpected type {m['VehicleTypeName']} for {t}")
            makes.append({"make_id": m["MakeId"], "make_name": m["MakeName"].strip(), "vehicle_type": t})
    if sum(m["vehicle_type"] == "Passenger Car" for m in makes) < 100:
        raise SystemExit("too few passenger-car makes")
    write("vpic-make-types.csv", makes)
    models = []
    for m in makes:
        if m["vehicle_type"] not in MODEL_TYPES:
            continue
        path = f"GetModelsForMakeIdYear/makeId/{m['make_id']}/vehicletype/{urllib.parse.quote(m['vehicle_type'])}?format=csv"
        for r in csv.DictReader(io.StringIO(get(path))):
            if r["vehicletypename"].strip() != m["vehicle_type"] or int(r["make_id"]) != m["make_id"]:
                raise SystemExit(f"unexpected row {r}")
            models.append({"make_id": m["make_id"], "model_id": int(r["model_id"]), "model_name": r["model_name"].strip(), "vehicle_type": m["vehicle_type"]})
    write("vpic-models.csv", models)
    print(len(allm), "makes;", len(makes), "make-type pairs;", len(models), "model-type rows")


if __name__ == "__main__":
    main()
