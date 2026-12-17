"""WP11, step 0: coordinates of the cities (centroid of the main municipality).

    python empirics/code/ride_hailing/00_geo.py

Source: CONABIO's 2020 municipal boundaries (derived from INEGI's Marco Geoestadístico) in the public
repository PhantomInsights/mexico-geojson, downloaded into the uncommitted empirics/data/raw/geo_mx/.
Writes inputs/city_coordinates.csv (committed). Run only to rebuild that file.
"""
import hashlib
import json
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd  # noqa: E402
from shapely.geometry import shape  # noqa: E402

from rh_config import INPUTS, ROOT  # noqa: E402

RAW = ROOT / "empirics" / "data" / "raw" / "geo_mx"
BASE = "https://raw.githubusercontent.com/PhantomInsights/mexico-geojson/main/2020/states/"
STATE_FILE = {1: "Aguascalientes", 2: "Baja California", 3: "Baja California Sur", 4: "Campeche", 5: "Coahuila de Zaragoza", 6: "Colima", 7: "Chiapas",
              8: "Chihuahua", 9: "Ciudad de México", 10: "Durango", 11: "Guanajuato", 12: "Guerrero", 13: "Hidalgo", 14: "Jalisco", 15: "México",
              16: "Michoacán de Ocampo", 17: "Morelos", 18: "Nayarit", 19: "Nuevo León", 20: "Oaxaca", 21: "Puebla", 22: "Querétaro", 23: "Quintana Roo",
              24: "San Luis Potosí", 25: "Sinaloa", 26: "Sonora", 27: "Tabasco", 28: "Tamaulipas", 29: "Tlaxcala", 30: "Veracruz de Ignacio de la Llave",
              31: "Yucatán", 32: "Zacatecas"}
# main municipality where its name differs from the city's
MAIN = {1: (9, "Cuauhtémoc"), 6: (5, "Torreón"), 13: (12, "Acapulco de Juárez"), 18: (27, "Centro"), 20: (8, "Juárez"), 31: (20, "Oaxaca de Juárez"),
        41: (23, "Benito Juárez"), 42: (4, "Carmen"), 43: (13, "Pachuca de Soto")}


def norm(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()


def features(ent):
    RAW.mkdir(parents=True, exist_ok=True)
    f = RAW / f"{ent:02d}.json"
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(BASE + urllib.parse.quote(STATE_FILE[ent]) + ".json", timeout=120).read())
    return json.loads(f.read_text(encoding="utf-8"))["features"], hashlib.sha256(f.read_bytes()).hexdigest()


def main():
    e = pd.read_csv(INPUTS / "platform_entry.csv", dtype={"states": str})
    rows = []
    for r in e.itertuples():
        ent, name = MAIN.get(r.cd_a, (int(r.states.split(";")[0]), r.city))
        fs, sha = features(ent)
        hit = [f for f in fs if norm(name) == norm(next(str(v) for k, v in f["properties"].items() if k.upper() in ("NOM_MUN", "NOMGEO", "MUN_NAME", "NAME")))]
        if len(hit) != 1:
            raise ValueError(f"{r.city}: {len(hit)} municipalities named {name} in state {ent}")
        c = shape(hit[0]["geometry"]).centroid
        rows.append({"cd_a": r.cd_a, "city": r.city, "ent": ent, "municipality": name, "lat": round(c.y, 4), "lon": round(c.x, 4), "source_sha256": sha})
    pd.DataFrame(rows).to_csv(INPUTS / "city_coordinates.csv", index=False)
    print(pd.DataFrame(rows).iloc[:, :6].to_string())


if __name__ == "__main__":
    main()
