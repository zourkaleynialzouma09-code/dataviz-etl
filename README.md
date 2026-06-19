
# Projet DataViz ETL transports Île-de-France

## Objectif
Ce projet analyse l'impact des nouveaux rythmes de vie, notamment le télétravail et les horaires décalés, sur les pics de fréquentation des transports en commun en Île-de-France.

## Problématique
Comment les nouveaux rythmes de vie ont-ils modifié les pics de fréquentation sur le réseau de transport en Île-de-France ?

## Fonctionnalités
- Collecte et exploitation de données ouvertes au format CSV.
- Pipeline ETL en Python : extraction, nettoyage, transformation, export.
- Génération automatique de fichiers JSON exploitables par l'interface web.
- Tableau de bord responsive avec Chart.js.
- Graphiques : évolution annuelle, Top stations, répartition par réseau, analyse du pôle La Défense.
- Recherche et filtres sur les stations.
- Page d'interprétation pour présenter les résultats au jury.

## Installation
```bash
pip install -r requirements.txt
python run.py
cd web
python -m http.server 8000
```
Ouvrir ensuite : http://localhost:8000

## Arborescence
```text
data/raw       fichiers CSV d'origine
data/cleaned   fichiers nettoyés générés par le pipeline
data/json      indicateurs JSON générés
etl            scripts Python du pipeline
web            interface HTML/CSS/JavaScript/Chart.js
docs           documentation pour l'épreuve E6
tests          test unitaire simple
```


