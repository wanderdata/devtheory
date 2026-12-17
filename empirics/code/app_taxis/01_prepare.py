"""WP12, step 1: one row per trip from INEGI's travel survey of 2017, and the district geography.

    python empirics/code/app_taxis/01_prepare.py

Needs the survey's DBF files and the district polygons in empirics/data/raw/eod2017/ (uncommitted).
Writes trips.parquet and design.parquet there, and output/app_taxis/districts.geojson (committed).
"""
import json
import struct
import sys
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from at_config import APP, CAR, CENTRE, OUT, PREPARED, RAW, STREET, TRANSIT, WALK  # noqa: E402


def read_dbf(path, columns=None):
    """dBase III table as a DataFrame of stripped strings."""
    b = Path(path).read_bytes()
    n, head, size = struct.unpack("<IHH", b[4:12])
    fields = []
    for i in range(32, head - 1, 32):
        if b[i] == 13:
            break
        fields.append((b[i:i + 11].split(b"\0")[0].decode("ascii"), b[i + 16]))
    a = np.frombuffer(b, np.dtype([("_", "S1")] + [(f, f"S{k}") for f, k in fields]), n, head)
    return pd.DataFrame({f: np.char.strip(np.char.decode(a[f], "latin-1")) for f, _ in fields if columns is None or f in columns})


def geography():
    """Polygons of 186 districts: centroids (UTM, m), areas, and a simplified GeoJSON for maps."""
    import shapefile
    from pyproj import Transformer
    from shapely.geometry import MultiPolygon, mapping, shape
    from shapely.geometry.polygon import orient
    from shapely.ops import transform
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        r = shapefile.Reader(str(RAW / "distritos" / "PSIG_186_DTTO"), encoding="utf-8")
        rec = [(x.record[0], x.record[1], shape(x.shape.__geo_interface__)) for x in r.shapeRecords()]
    to = Transformer.from_crs(32614, 4326, always_xy=True).transform
    feats, rows = [], []
    for d, name, g in rec:
        s = transform(to, g.simplify(60))
        parts = s.geoms if s.geom_type == "MultiPolygon" else [s]
        s = MultiPolygon([orient(p, -1.0) for p in parts])                    # clockwise, as Plotly's map layer needs
        m = json.loads(json.dumps(mapping(s)), parse_float=lambda v: round(float(v), 4))
        feats.append({"type": "Feature", "id": d, "properties": {"name": name}, "geometry": m})
        rows.append({"district": d, "name": name, "x": g.centroid.x, "y": g.centroid.y, "km2": g.area / 1e6})
    (OUT / "districts.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return pd.DataFrame(rows).set_index("district")


def distance(g, a, b):
    """km between centroids; within a district, 0.905 x the radius of a circle of the same area."""
    ga, gb = g.reindex(a), g.reindex(b)
    d = np.hypot(ga["x"].to_numpy() - gb["x"].to_numpy(), ga["y"].to_numpy() - gb["y"].to_numpy()) / 1000
    return np.where(np.asarray(a) == np.asarray(b), 0.905 * np.sqrt(ga["km2"].to_numpy() / np.pi), d)


def main():
    if not (RAW / "TVIAJE.DBF").exists():
        print("No microdata: step 1 skipped (the committed results are used).")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    g = geography()
    v = read_dbf(RAW / "TVIAJE.DBF", ["ID_VIA", "ID_SOC", "P5_3", "DTO_ORIGEN", "DTO_DEST", "P5_9_1", "P5_9_2", "P5_10_1", "P5_10_2", "P5_13", "ESTRATO", "FACTOR",
                                      "UPM_DIS", "EST_DIS", "SEXO", "EDAD"])
    t = read_dbf(RAW / "TTRANSPORTE.DBF", ["ID_VIA", "P5_14", "P5_16_1_1", "P5_16_1_2", "P5_16_2"])
    s = read_dbf(RAW / "TSDEM.DBF", ["ID_SOC", "ID_HOG", "NIV", "P3_7", "ENT"]).set_index("ID_SOC")
    h = read_dbf(RAW / "THOGAR.DBF", ["ID_HOG", "P2_1_1"]).set_index("ID_HOG")["P2_1_1"]
    t["min"] = np.where(t["P5_16_1_1"] == "99", np.nan, t["P5_16_1_1"].astype(float) * 60 + t["P5_16_1_2"].astype(float))
    t["cost"] = pd.to_numeric(t["P5_16_2"], errors="coerce").replace(999, np.nan)
    by = t.groupby("ID_VIA")
    modes = by["P5_14"].agg(lambda x: " ".join(sorted(set(x))))
    d = pd.DataFrame({"id": v["ID_VIA"], "person": v["ID_SOC"], "weekday": v["P5_3"] == "1", "o": v["DTO_ORIGEN"], "d": v["DTO_DEST"], "w": v["FACTOR"].astype(float),
                      "psu": v["UPM_DIS"], "stratum": v["EST_DIS"], "level": v["ESTRATO"].astype(int), "woman": v["SEXO"] == "2", "age": v["EDAD"].astype(int),
                      "purpose": v["P5_13"], "modes": v["ID_VIA"].map(modes)})
    hh, mm, eh, em = (pd.to_numeric(v[c]).replace(99, np.nan) for c in ("P5_9_1", "P5_9_2", "P5_10_1", "P5_10_2"))
    d["hour"] = hh
    dur = (eh * 60 + em) - (hh * 60 + mm)
    d["duration"] = np.where(dur < 0, dur + 1440, dur)
    d["app"], d["street"], d["car"] = (d["modes"].str.contains(m) for m in (APP, STREET, CAR))
    d["transit"] = d["modes"].str.contains("|".join(TRANSIT))
    motor = d["modes"].str.split().map(lambda x: [m for m in x if m != WALK])
    d["single_taxi"] = motor.map(lambda x: x in ([APP], [STREET]))
    stages = t[t["P5_14"].isin([APP, STREET])].groupby("ID_VIA")
    d["taxi_cost"], d["taxi_min"] = d["id"].map(stages["cost"].sum(min_count=1)), d["id"].map(stages["min"].sum(min_count=1))
    p = s.reindex(d["person"])
    d["school"], d["activity"], d["state"] = p["NIV"].to_numpy(), p["P3_7"].to_numpy(), p["ENT"].to_numpy()
    d["home_car"] = (h.reindex(p["ID_HOG"]).astype(int) > 0).to_numpy()
    d["km"] = distance(g, d["o"], d["d"])
    d["km_centre"] = distance(g, d["o"], np.full(len(d), CENTRE))
    d.to_parquet(PREPARED, index=False)
    q = read_dbf(RAW / "TSDEM.DBF", ["ID_SOC", "EDAD", "SEXO", "NIV", "P4_2", "ESTRATO", "FACTOR", "UPM_DIS", "EST_DIS"])
    q.to_parquet(RAW / "persons.parquet", index=False)
    print(len(d), "trips;", int(d["app"].sum()), "by app taxi;", len(g), "districts with polygon")
    return 0


if __name__ == "__main__":
    sys.exit(main())
