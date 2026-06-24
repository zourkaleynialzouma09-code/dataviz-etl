"""
Nettoyage des données du projet Dataviz ETL.
"""

import pandas as pd


TYPE_JOUR_LABELS = {
    "JOHV": "Jour ouvré hors vacances",
    "JOVS": "Jour ouvré vacances scolaires",
    "SA": "Samedi",
    "DIJFP": "Dimanche ou jour férié",
}


def normalize_text(value: object) -> str:
    """
    Nettoie une valeur texte.
    """
    if pd.isna(value):
        return "Non renseigné"

    return str(value).strip().replace("  ", " ")


def normalize_title(value: object) -> str:
    """
    Nettoie une valeur texte et met la première lettre en majuscule.
    """
    return normalize_text(value).title()


def normalize_type_jour(value: object) -> str:
    """
    Transforme les codes de type de jour en libellés lisibles.
    """
    code = normalize_text(value).upper()
    return TYPE_JOUR_LABELS.get(code, code)


def clean_trafic(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoie le jeu de données annuel des stations.
    """
    columns = {
        "Rang": "rang",
        "Réseau": "reseau",
        "Station": "station",
        "Trafic": "trafic",
        "Ville": "ville",
        "Arrondissement pour Paris": "arrondissement_paris",
    }

    df = df.rename(columns=columns)

    expected_columns = [
        "rang",
        "reseau",
        "station",
        "trafic",
        "ville",
        "arrondissement_paris",
        "annee",
        "source_fichier",
    ]

    existing_columns = [
        column for column in expected_columns
        if column in df.columns
    ]

    df = df[existing_columns].copy()

    df["rang"] = pd.to_numeric(df["rang"], errors="coerce")
    df["trafic"] = pd.to_numeric(df["trafic"], errors="coerce")
    df["annee"] = pd.to_numeric(df["annee"], errors="coerce")

    df["reseau"] = df["reseau"].apply(normalize_title)
    df["station"] = df["station"].apply(normalize_title)
    df["ville"] = df["ville"].apply(normalize_title)

    df = df.dropna(subset=["trafic", "annee", "station"])
    df = df[df["trafic"] >= 0]

    df = df.drop_duplicates(
        subset=["annee", "reseau", "station", "ville"],
        keep="first"
    )

    df["annee"] = df["annee"].astype(int)
    df["trafic"] = df["trafic"].astype(int)

    return df.sort_values(
        ["annee", "rang", "station"]
    ).reset_index(drop=True)


def clean_defense(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoie le jeu de données spécifique au pôle La Défense.
    """
    columns = {
        "date": "date",
        "Type_Jour": "type_jour",
        "Total": "total",
    }

    df = df.rename(columns=columns).copy()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["type_jour"] = df["type_jour"].apply(normalize_type_jour)
    df["total"] = pd.to_numeric(df["total"], errors="coerce")

    df = df.dropna(subset=["date", "total"])
    df = df[df["total"] >= 0]

    df["annee"] = df["date"].dt.year
    df["mois"] = df["date"].dt.month
    df["mois_libelle"] = df["date"].dt.strftime("%Y-%m")
    df["total"] = df["total"].astype(int)

    return df.sort_values("date").reset_index(drop=True)