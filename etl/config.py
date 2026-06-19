
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"
CLEANED_DIR = ROOT_DIR / "data" / "cleaned"
JSON_DIR = ROOT_DIR / "data" / "json"
WEB_DATA_DIR = ROOT_DIR / "web" / "data"

TRAFIC_PATTERN = "trafic-annuel-entrant-par-station-du-reseau-ferre-*.csv"
DEFENSE_FILE = "frequentation-du-pole-de-la-defense-experimentation-lissage-des-heures-de-pointe.csv"

MIN_YEAR = 2016
MAX_YEAR = 2021
