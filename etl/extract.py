
"""Extraction des fichiers CSV bruts.

Ce module reste volontairement simple : le jour de l'examen, il est facile
d'ajouter une nouvelle source CSV ou de changer le séparateur.
"""

import re
from pathlib import Path
import pandas as pd

from etl.config import RAW_DIR, TRAFIC_PATTERN, DEFENSE_FILE


def read_csv_semicolon(path: Path) -> pd.DataFrame:
    """Lit un CSV Open Data au format français séparé par des points-virgules."""
    return pd.read_csv(path, sep=";", encoding="utf-8")


def extract_year_from_filename(filename: str) -> int:
    """Récupère l'année présente dans le nom du fichier."""
    match = re.search(r"(20\d{2})", filename)
    if not match:
        raise ValueError(f"Année introuvable dans le fichier : {filename}")
    return int(match.group(1))


def extract_trafic_files() -> pd.DataFrame:
    """Fusionne les fichiers annuels de trafic en ajoutant une colonne annee."""
    frames: list[pd.DataFrame] = []
    files = sorted(RAW_DIR.glob(TRAFIC_PATTERN))
    if not files:
        raise FileNotFoundError("Aucun fichier annuel de trafic trouvé dans data/raw.")

    for file in files:
        df = read_csv_semicolon(file)
        df["annee"] = extract_year_from_filename(file.name)
        df["source_fichier"] = file.name
        frames.append(df)

    return pd.concat(frames, ignore_index=True)


def extract_defense_file() -> pd.DataFrame:
    """Extrait les données de fréquentation du pôle La Défense."""
    path = RAW_DIR / DEFENSE_FILE
    if not path.exists():
        raise FileNotFoundError(f"Fichier La Défense introuvable : {path}")
    return read_csv_semicolon(path)
