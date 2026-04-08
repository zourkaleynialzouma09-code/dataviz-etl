# Data Visualisation ETL

Projet de data visualisation réalisé dans le cadre du BTS SIO, option SLAM.

## Problématique

Comment les nouveaux rythmes de vie (télétravail, horaires décalés) ont-ils modifié les pics de fréquentation sur le réseau de transport en Île-de-France ?

## Objectif

Développer une plateforme permettant :
- d’exploiter un jeu de données lié aux transports en commun ;
- de traiter les données via un pipeline ETL (Extract, Transform, Load) ;
- de visualiser les résultats à l’aide de graphiques ;
- d’analyser les évolutions des heures de pointe.

## Fonctionnement

Le projet repose sur un pipeline ETL :

- Extract : récupération des données
- Transform : nettoyage et transformation des données
- Load : préparation des données pour la visualisation

Les données sont ensuite affichées dans une interface web.

## Technologies

- Python
- HTML
- CSS
- JavaScript
- Chart.js

## Structure du projet

etl/        -> scripts Python du pipeline ETL  
data/       -> données brutes et données transformées  
web/        -> interface de visualisation  
docs/       -> captures d’écran  

## Installation

Installer les dépendances :

pip install -r requirements.txt

## Exécution

Lancer les scripts ETL :

python etl/extract.py  
python etl/transform.py  
python etl/load.py  

## Visualisation

Ouvrir le fichier suivant dans un navigateur :

web/index.html

## Auteur

Alzouma Zourkaleyni Abdoul Wahid