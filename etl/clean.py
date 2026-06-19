
"""Nettoyage des données.

Les fonctions sont découpées pour pouvoir être modifiées facilement lors de
l'épreuve pratique : renommage, suppression des lignes invalides, typage, etc.
"""

import pandas as pd


def normalize_text(value: object) -> str:
    """Nettoie une valeur texte : espaces, casse et valeurs manquantes."""
    if pd.isna(value):
        return "Non renseigné"
    return str(value).strip().replace("  ", " ").title()


def clean_trafic(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie le jeu de données annuel des stations."""
    columns = {
        "Rang": "rang",
        "Réseau": "reseau",
        "Station": "station",
        "Trafic": "trafic",
        "Ville": "ville",
        "Arrondissement pour Paris": "arrondissement_paris",
    }
    df = df.rename(columns=columns)

    expected = ["rang", "reseau", "station", "trafic", "ville", "arrondissement_paris", "annee", "source_fichier"]
    df = df[[col for col in expected if col in df.columns]].copy()

    df["rang"] = pd.to_numeric(df["rang"], errors="coerce")
    df["trafic"] = pd.to_numeric(df["trafic"], errors="coerce")
    df["annee"] = pd.to_numeric(df["annee"], errors="coerce")

    df["reseau"] = df["reseau"].apply(normalize_text)
    df["station"] = df["station"].apply(normalize_text)
    df["ville"] = df["ville"].apply(normalize_text)

    df = df.dropna(subset=["trafic", "annee", "station"])
    df = df[df["trafic"] >= 0]
    df = df.drop_duplicates(subset=["annee", "reseau", "station", "ville"], keep="first")
    df["annee"] = df["annee"].astype(int)
    df["trafic"] = df["trafic"].astype(int)

    return df.sort_values(["annee", "rang", "station"]).reset_index(drop=True)


def clean_defense(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie le jeu de données spécifique au pôle La Défense."""
    df = df.rename(columns={"date": "date", "Type_Jour": "type_jour", "Total": "total"}).copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["type_jour"] = df["type_jour"].apply(normalize_text)
    df["total"] = pd.to_numeric(df["total"], errors="coerce")
    df = df.dropna(subset=["date", "total"])
    df = df[df["total"] >= 0]
    df["annee"] = df["date"].dt.year
    df["mois"] = df["date"].dt.month
    df["mois_libelle"] = df["date"].dt.strftime("%Y-%m")
    df["total"] = df["total"].astype(int)
    return df.sort_values("date").reset_index(drop=True)
