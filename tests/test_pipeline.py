
import pandas as pd

from etl.clean import clean_trafic


def test_clean_trafic_removes_invalid_rows():
    df = pd.DataFrame({
        "Rang": [1, 2],
        "Réseau": ["Métro", "RER"],
        "Station": ["A", None],
        "Trafic": [1000, -5],
        "Ville": ["Paris", "Paris"],
        "Arrondissement pour Paris": [1, 2],
        "annee": [2021, 2021],
        "source_fichier": ["test.csv", "test.csv"],
    })
    cleaned = clean_trafic(df)
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["station"] == "A"
