"""Settings for WP11: a foreign-owned ride-hailing platform in a dual economy."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
for p in (ROOT, HERE.parent / "enoe", HERE):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

INPUTS = HERE / "inputs"
RAW = ROOT / "empirics" / "data" / "raw" / "enoe"
INTERIM = ROOT / "empirics" / "data" / "raw" / "enoe_interim" / "ride_hailing"   # microdata: never committed
OUT = ROOT / "empirics" / "output" / "ride_hailing"

SEED = 20261215
MAX_CITY = 52                 # self-represented cities (CD_A)
PASSENGER = 4850              # ENOE industry code for land passenger transport
DRIVER = 8342                 # SINCO: drivers of buses, vans, taxis and passenger cars


def tindex(year, q):
    """Quarter index, 2005Q1 = 0."""
    return (year - 2005) * 4 + q - 1
