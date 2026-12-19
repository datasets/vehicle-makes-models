"""Build data/*.csv from the vPIC downloads in archive/.

    python3 scripts/build.py
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def read(name):
    return list(csv.DictReader(open(ROOT / "archive" / name, encoding="utf-8")))


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    (ROOT / "data").mkdir(exist_ok=True)
    makes = sorted(read("vpic-all-makes.csv"), key=lambda m: int(m["make_id"]))
    names = {m["make_id"]: m["make_name"] for m in makes}
    types = read("vpic-make-types.csv")
    pairs = sorted({(t["make_id"], t["vehicle_type"]) for t in types}, key=lambda p: (int(p[0]), p[1]))
    by_make = collections.defaultdict(list)
    for mid, vt in pairs:
        by_make[mid].append(vt)
    write("makes.csv", [{"make_id": m["make_id"], "make_name": m["make_name"], "vehicle_types": "; ".join(by_make.get(m["make_id"], []))} for m in makes])
    write("make-vehicle-types.csv", [{"make_id": mid, "make_name": names.get(mid, next(t["make_name"] for t in types if t["make_id"] == mid)), "vehicle_type": vt} for mid, vt in pairs])
    models = read("vpic-models.csv")
    seen = set()
    out = []
    for m in sorted(models, key=lambda m: (names.get(m["make_id"], ""), m["model_name"].lower(), m["vehicle_type"])):
        k = (m["model_id"], m["vehicle_type"])
        if k in seen:
            continue
        seen.add(k)
        out.append({"make_id": m["make_id"], "make_name": names.get(m["make_id"], ""), "model_id": m["model_id"], "model_name": m["model_name"], "vehicle_type": m["vehicle_type"]})
    write("models.csv", out)
    count = collections.Counter(vt for _, vt in pairs)
    write("vehicle-types.csv", [{"vehicle_type": vt, "makes": n, "share_of_makes_pct": round(100 * n / len(makes), 1)} for vt, n in count.most_common()])
    print(len(makes), "makes;", len(pairs), "make-type pairs;", len(out), "models")


if __name__ == "__main__":
    main()
