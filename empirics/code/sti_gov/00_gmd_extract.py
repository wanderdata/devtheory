"""Build the committed extract of general-government expenditure (% of GDP) from the GMD (D-074).

    python empirics/code/sti_gov/00_gmd_extract.py [path/to/chainlinked_govexp_GDP.dta]

Not part of run_all.py: the extract it writes is committed, and the raw file is not.
Without an argument the raw file is downloaded from the Global Macro Database repository
on GitHub at a pinned commit; either way its SHA-256 is checked before use.

The extract keeps two columns for the countries in scope, 2000-2024: the IMF World Economic
Outlook series as included in the GMD (IMF_WEO_govexp_GDP, used in the analysis) and the
GMD's own chain-linked series (govexp_GDP, kept for reference). The GMD Research Use Terms
allow the specific data used in a paper to be included in its replication package with a
clear label; the rest of the GMD is not redistributed.
"""
import hashlib
import sys
import tempfile
import urllib.request
from pathlib import Path

import pandas as pd

from config import GMD_EXTRACT, SCOPE

COMMIT = "2930dade4a9afefee614eb79091b6de3d90933e3"
URL = (f"https://raw.githubusercontent.com/KMueller-Lab/Global-Macro-Database/{COMMIT}/"
       "data/final/chainlinked_govexp_GDP.dta")
SHA256 = "7d1898f1094fe326f3c3ddcebc0ffc1b4edaed4c53bf7de25936ae110c60941e"


def main():
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
    else:
        raw = Path(tempfile.mkdtemp()) / "chainlinked_govexp_GDP.dta"
        urllib.request.urlretrieve(URL, raw)
    digest = hashlib.sha256(raw.read_bytes()).hexdigest()
    if digest != SHA256:
        raise SystemExit(f"SHA-256 mismatch: {digest}")
    d = pd.read_stata(raw)
    d = d[d["ISO3"].isin(SCOPE) & d["year"].between(2000, 2024)]
    out = (d[["ISO3", "year", "IMF_WEO_govexp_GDP", "govexp_GDP"]]
           .rename(columns={"ISO3": "iso3", "IMF_WEO_govexp_GDP": "weo_govexp_gdp", "govexp_GDP": "gmd_govexp_gdp"})
           .assign(year=lambda x: x["year"].astype(int))
           .sort_values(["iso3", "year"]))
    out["weo_govexp_gdp"] = out["weo_govexp_gdp"].round(4)
    out["gmd_govexp_gdp"] = out["gmd_govexp_gdp"].round(4)
    GMD_EXTRACT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(GMD_EXTRACT, index=False)
    print(f"{len(out)} rows -> {GMD_EXTRACT}")


if __name__ == "__main__":
    main()
