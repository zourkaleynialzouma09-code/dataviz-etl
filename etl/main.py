
"""Point d'entrée du pipeline ETL."""

from etl.extract import extract_trafic_files, extract_defense_file
from etl.clean import clean_trafic, clean_defense
from etl.transform import (
    build_kpis,
    evolution_annuelle,
    top_stations,
    repartition_reseau,
    historique_stations,
    station_variations,
    defense_par_mois,
    defense_par_type_jour,
    defense_avant_apres_2020,
)
from etl.export import export_csv, export_json


def run_pipeline() -> None:
    print("[1/4] Extraction des données...")
    trafic_raw = extract_trafic_files()
    defense_raw = extract_defense_file()

    print("[2/4] Nettoyage des données...")
    trafic_clean = clean_trafic(trafic_raw)
    defense_clean = clean_defense(defense_raw)
    export_csv(trafic_clean, "trafic_annuel_clean.csv")
    export_csv(defense_clean, "defense_clean.csv")

    print("[3/4] Transformation des indicateurs...")
    indicators = {
        "kpis.json": build_kpis(trafic_clean, defense_clean),
        "evolution_annuelle.json": evolution_annuelle(trafic_clean),
        "top_stations.json": top_stations(trafic_clean),
        "repartition_reseau.json": repartition_reseau(trafic_clean),
        "historique_stations.json": historique_stations(trafic_clean),
        "station_variations.json": station_variations(trafic_clean),
        "defense_mois.json": defense_par_mois(defense_clean),
        "defense_type_jour.json": defense_par_type_jour(defense_clean),
        "defense_avant_apres.json": defense_avant_apres_2020(defense_clean),
    }

    print("[4/4] Export JSON vers le site web...")
    for filename, data in indicators.items():
        export_json(data, filename)

    print("Pipeline terminé avec succès.")


if __name__ == "__main__":
    run_pipeline()
