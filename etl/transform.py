
"""Transformation des données nettoyées en indicateurs exploitables.

Chaque fonction produit une structure simple : liste de dictionnaires ou dict.
Cela permet à Chart.js de consommer facilement les fichiers JSON.
"""

import pandas as pd


def build_kpis(trafic: pd.DataFrame, defense: pd.DataFrame) -> dict:
    latest_year = int(trafic["annee"].max())
    latest = trafic[trafic["annee"] == latest_year]
    previous = trafic[trafic["annee"] == latest_year - 1]
    latest_total = int(latest["trafic"].sum())
    previous_total = int(previous["trafic"].sum()) if not previous.empty else latest_total
    variation = round(((latest_total - previous_total) / previous_total) * 100, 2) if previous_total else 0
    return {
        "annee_reference": latest_year,
        "nb_stations": int(latest["station"].nunique()),
        "trafic_total": latest_total,
        "variation_vs_annee_precedente": variation,
        "moyenne_defense": int(defense["total"].mean()),
    }


def evolution_annuelle(trafic: pd.DataFrame) -> list[dict]:
    data = trafic.groupby("annee", as_index=False)["trafic"].sum()
    data["trafic"] = data["trafic"].astype(int)
    data["variation_pct"] = data["trafic"].pct_change().fillna(0).mul(100).round(2)
    return data.to_dict(orient="records")


def top_stations(trafic: pd.DataFrame, year: int | None = None, limit: int = 10) -> list[dict]:
    if year is None:
        year = int(trafic["annee"].max())
    data = trafic[trafic["annee"] == year].nlargest(limit, "trafic")
    return data[["annee", "rang", "station", "reseau", "ville", "trafic"]].to_dict(orient="records")


def repartition_reseau(trafic: pd.DataFrame) -> list[dict]:
    latest_year = int(trafic["annee"].max())
    data = trafic[trafic["annee"] == latest_year].groupby("reseau", as_index=False)["trafic"].sum()
    data["trafic"] = data["trafic"].astype(int)
    return data.to_dict(orient="records")


def historique_stations(trafic: pd.DataFrame) -> list[dict]:
    cols = ["annee", "station", "reseau", "ville", "trafic"]
    return trafic[cols].sort_values(["station", "annee"]).to_dict(orient="records")


def station_variations(trafic: pd.DataFrame) -> list[dict]:
    first_year = int(trafic["annee"].min())
    last_year = int(trafic["annee"].max())
    first = trafic[trafic["annee"] == first_year][["station", "reseau", "ville", "trafic"]].rename(columns={"trafic": "trafic_debut"})
    last = trafic[trafic["annee"] == last_year][["station", "reseau", "ville", "trafic"]].rename(columns={"trafic": "trafic_fin"})
    merged = last.merge(first, on=["station", "reseau", "ville"], how="inner")
    merged["variation"] = merged["trafic_fin"] - merged["trafic_debut"]
    merged["variation_pct"] = (merged["variation"] / merged["trafic_debut"] * 100).round(2)
    return merged.sort_values("variation_pct", ascending=False).to_dict(orient="records")


def defense_par_mois(defense: pd.DataFrame) -> list[dict]:
    data = defense.groupby("mois_libelle", as_index=False)["total"].mean()
    data["total"] = data["total"].round(0).astype(int)
    return data.to_dict(orient="records")


def defense_par_type_jour(defense: pd.DataFrame) -> list[dict]:
    data = defense.groupby("type_jour", as_index=False)["total"].mean()
    data["total"] = data["total"].round(0).astype(int)
    return data.to_dict(orient="records")


def defense_avant_apres_2020(defense: pd.DataFrame) -> list[dict]:
    data = defense.copy()
    data["periode"] = data["annee"].apply(lambda y: "Avant 2020" if y < 2020 else "Depuis 2020")
    result = data.groupby("periode", as_index=False)["total"].mean()
    result["total"] = result["total"].round(0).astype(int)
    return result.to_dict(orient="records")
