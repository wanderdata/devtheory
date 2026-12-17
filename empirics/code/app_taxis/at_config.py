"""Paths and definitions of WP12 (app-based taxis in the Valley of Mexico)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "empirics" / "data" / "raw" / "eod2017"          # uncommitted; files and hashes in empirics/data/source/README.md
OUT = ROOT / "empirics" / "output" / "app_taxis"
PREPARED = RAW / "trips.parquet"
TRANSIT = ["02", "05", "06", "08", "10", "11", "12", "13", "15"]      # colectivo, metro, buses, trolleybus, BRT, rail, cable car
APP, STREET, CAR, WALK = "03", "04", "01", "14"
CENTRE = "001"                                                        # district of the Centro Histórico
STRATA = {1: "Low", 2: "Lower middle", 3: "Upper middle", 4: "High"}
CV_MAX = 0.30
