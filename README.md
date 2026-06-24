# DataViz ETL — Projet E6 BTS SIO SLAM

## Présentation

Ce projet analyse des données de fréquentation des transports en commun en Île-de-France afin de produire des indicateurs lisibles dans une interface web.

Le projet repose sur un pipeline ETL développé en Python. Il permet de récupérer des fichiers CSV, de nettoyer les données, de calculer des indicateurs, puis d’exporter les résultats au format JSON pour les afficher avec Chart.js.

## Problématique

Comment la fréquentation des transports en commun en Île-de-France a-t-elle évolué ces dernières années, notamment autour de la période 2020 ?

## Fonctionnalités

* Extraction de fichiers CSV.
* Nettoyage automatique des données avec Python et Pandas.
* Fusion des fichiers annuels dans un fichier nettoyé unique.
* Génération d’indicateurs au format JSON.
* Affichage des données dans une interface web responsive.
* Visualisation des résultats avec Chart.js.
* Pages d’analyse : accueil, stations, évolution, pôle La Défense et interprétation.
* Tests unitaires avec Pytest.

## Technologies utilisées

* Python
* Pandas
* Pytest
* HTML
* CSS
* JavaScript
* Chart.js

## Structure du projet

```text
data/raw        Données CSV d'origine
data/cleaned    Données nettoyées générées par le pipeline
data/json       Indicateurs JSON générés par le pipeline
etl             Code Python du pipeline ETL
web             Interface web HTML/CSS/JavaScript
tests           Tests unitaires
run.py          Point d'entrée principal du projet
```

## Installation

Installer les dépendances du projet :

```bash
pip install -r requirements.txt
```

## Lancer le pipeline ETL

Depuis la racine du projet :

```bash
python run.py
```

Cette commande exécute les étapes suivantes :

1. extraction des données CSV ;
2. nettoyage des données ;
3. transformation en indicateurs ;
4. export des résultats en JSON ;
5. copie des fichiers JSON dans le dossier `web/data`.

## Lancer l'interface web

Depuis la racine du projet :

```bash
cd web
python -m http.server 8000
```

Puis ouvrir dans le navigateur :

```text
http://localhost:8000
```

Le terminal doit rester ouvert pendant l’utilisation du site.

## Lancer les tests

Depuis la racine du projet :

```bash
pytest
```

## Fonctionnement général

Les fichiers CSV d’origine sont placés dans `data/raw`.

Le pipeline Python traite ces fichiers et génère :

* des fichiers nettoyés dans `data/cleaned` ;
* des indicateurs JSON dans `data/json` ;
* une copie des JSON dans `web/data`.

L’interface web lit ensuite les fichiers JSON avec JavaScript et affiche les graphiques avec Chart.js.

## Utilisation de Chart.js

Chart.js est chargé via CDN dans les pages HTML :

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
```

Le code JavaScript du projet est séparé dans le dossier `web/js`.

Les principaux fichiers sont :

```text
web/js/data.js
web/js/dashboard.js
web/js/evolution.js
web/js/defense.js
web/js/stations.js
```

## Objectif du projet

L’objectif est de montrer une chaîne complète de traitement de données :

```text
Données brutes → Nettoyage → Transformation → Export JSON → Visualisation web
```

Ce projet permet de présenter une solution simple, fonctionnelle et évolutive autour de la data visualisation.
