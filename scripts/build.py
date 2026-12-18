"""Build data/federal-employment.csv from the BLS API responses in archive/."""
import csv, glob, json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SERIES = {"CES9091000001": "federal", "CES9091100001": "federal_except_postal", "CES9091912001": "postal_service"}
vals, prelim = {}, set()
for path in sorted(glob.glob(os.path.join(ROOT, "archive", "bls-*.json"))):
    d = json.load(open(path))
    assert d["status"] == "REQUEST_SUCCEEDED", path
    for s in d["Results"]["series"]:
        col = SERIES[s["seriesID"]]
        for p in s["data"]:
            if not p["period"].startswith("M") or p["period"] == "M13":
                continue
            month = f"{p['year']}-{p['period'][1:]}-01"
            vals.setdefault(month, {})[col] = int(round(float(p["value"]) * 1000))
            if any(f.get("code") == "P" for f in p.get("footnotes", []) if f):
                prelim.add(month)
months = sorted(vals)
with open(os.path.join(ROOT, "data", "federal-employment.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "federal", "federal_except_postal", "postal_service", "preliminary"])
    for m in months:
        v = vals[m]
        w.writerow([m, v.get("federal", ""), v.get("federal_except_postal", ""), v.get("postal_service", ""), "true" if m in prelim else "false"])
print(len(months), months[0], months[-1])
