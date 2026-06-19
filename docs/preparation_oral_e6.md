
# Préparation orale E6

## Présentation en 1 minute
J'ai développé une plateforme de data visualisation permettant d'analyser l'évolution de la fréquentation des transports en commun en Île-de-France. Le projet s'appuie sur un pipeline ETL développé en Python. Les données ouvertes sont extraites, nettoyées, transformées puis exportées en JSON afin d'être affichées dans une interface web avec Chart.js.

## Compétences SLAM mobilisées
- Concevoir et développer une solution applicative.
- Assurer la maintenance corrective ou évolutive.
- Gérer et exploiter des données.
- Réaliser des tests.
- Rédiger une documentation technique et utilisateur.

## Exemple de modification possible
Le jury peut demander d'ajouter un Top 20 au lieu d'un Top 10. La modification se fait dans la fonction `top_stations()` du fichier `etl/transform.py`, en changeant le paramètre `limit`.
