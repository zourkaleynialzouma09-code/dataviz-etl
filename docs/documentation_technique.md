
# Documentation technique

## Architecture
Le projet est séparé en deux parties :

1. Pipeline ETL Python
2. Interface web de data visualisation

## Flux de traitement
```text
CSV bruts -> Extraction -> Nettoyage -> Transformation -> JSON -> Graphiques Chart.js
```

## Modules ETL
- `extract.py` : lecture des fichiers CSV et fusion des années.
- `clean.py` : typage des données, nettoyage des textes, suppression des lignes invalides.
- `transform.py` : création des indicateurs métiers.
- `export.py` : export CSV/JSON.
- `main.py` : orchestration complète.

## Données produites
- `kpis.json`
- `evolution_annuelle.json`
- `top_stations.json`
- `repartition_reseau.json`
- `historique_stations.json`
- `station_variations.json`
- `defense_mois.json`
- `defense_type_jour.json`
- `defense_avant_apres.json`

## Tests
Un test unitaire vérifie une partie du nettoyage des données :
```bash
pytest
```
