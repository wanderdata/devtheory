"""WP11, step 1: persons aged 15+ in the self-represented cities, every ENOE quarter.

    python empirics/code/ride_hailing/01_extract.py

Reads INEGI's zips in the uncommitted empirics/data/raw/enoe/ and writes one parquet file per
quarter to empirics/data/raw/enoe_interim/ride_hailing/. Nothing here is committed.
"""
import re
import sys
import zipfile
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd  # noqa: E402

from rh_config import INTERIM, MAX_CITY, RAW  # noqa: E402

KEY = ["cd_a", "ent", "con", "v_sel", "n_hog", "h_mud", "n_ren"]
NUM = ["cd_a", "ent", "r_def", "c_res", "sex", "eda", "anios_esc", "clase1", "clase2", "emp_ppal", "pos_ocu",
       "ingocup", "hrsocup", "t_tra", "seg_soc", "fac", "fac_tri"]


def quarters():
    out = set()
    for f in RAW.glob("*_csv.zip"):
        m = re.search(r"(20\d\d)_?trim(\d)", f.name.lower())
        out.add((int(m.group(1)), int(m.group(2))))
    return sorted(out)


def clean(c):
    c = c.replace("\ufeff", "").replace("ï»¿", "").strip().lower()
    return c[4:] if c in ("cve_ent", "cve_mun") else c


def table(y, q, name, cols):
    """One ENOE table, parsing only the columns needed (names cleaned as in enoe_io.read)."""
    import enoe_io
    f = next(f for f in RAW.glob("*_csv.zip") if re.search(rf"{y}_?trim{q}_csv", f.name.lower()))
    with zipfile.ZipFile(f) as z:
        m = next(n for n in z.namelist() if enoe_io._match(n.split("/")[-1], name, y, q))
        with z.open(m) as h:
            d = pd.read_csv(h, encoding="latin-1", usecols=lambda c: clean(c) in cols, low_memory=False,
                            dtype={"upm": str, "UPM": str})
    d.columns = [clean(c) for c in d.columns]
    return d.loc[:, ~d.columns.duplicated()]


def process(job):
    y, q = job
    dest = INTERIM / f"q_{y}_{q}.parquet"
    if dest.exists():
        return y, q, "cached"
    s = table(y, q, "sdem", set(KEY + ["n_ent", "tipo", "mun", "upm"] + NUM))
    keys = KEY + (["tipo"] if "tipo" in s.columns else [])
    for k in keys:
        s[k] = pd.to_numeric(s[k], errors="coerce")
    s = s[(pd.to_numeric(s["cd_a"]) <= MAX_CITY) & (pd.to_numeric(s["eda"], errors="coerce") >= 15)]
    n0 = len(s)
    for tab, cols in (("coe1", ["p3", "p4a", "p3r_anio"]), ("coe2", ["p7a", "p7c"])):
        c = table(y, q, tab, set(keys + cols))
        for k in keys:
            c[k] = pd.to_numeric(c[k], errors="coerce")
        s = s.merge(c.drop_duplicates(keys), on=keys, how="left")
    assert len(s) == n0
    s["year"], s["q"] = y, q
    s["n_ent"] = pd.to_numeric(s["n_ent"], errors="coerce")
    for c in NUM + ["p3", "p4a", "p3r_anio", "p7a", "p7c", "mun"]:
        s[c] = pd.to_numeric(s[c], errors="coerce") if c in s.columns else float("nan")
    s["w"] = s["fac_tri"].where(s["fac_tri"].notna(), s["fac"])
    s = s[(s["r_def"] == 0) & s["c_res"].isin([1, 3]) & s["eda"].between(15, 97) & (s["cd_a"] <= MAX_CITY)]
    s["upm"] = s["upm"].astype(str).str.strip()
    keep = ["con", "v_sel", "n_hog", "h_mud", "n_ren", "n_ent", "year", "q", "cd_a", "ent", "mun", "upm", "w", "sex", "eda", "anios_esc", "clase1", "clase2", "emp_ppal",
            "pos_ocu", "ingocup", "hrsocup", "t_tra", "p3", "p4a", "p3r_anio", "p7a", "p7c"]
    s[keep].to_parquet(dest, index=False)
    return y, q, len(s)


def main():
    qs = quarters()
    if not qs:
        print("No ENOE files: step 1 skipped.")
        return 0
    INTERIM.mkdir(parents=True, exist_ok=True)
    with Pool(2) as pool:
        for r in pool.imap_unordered(process, qs):
            print(*r, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
