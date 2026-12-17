# Analyse de données de capteurs

## Modèle scientifique et limites

Score z=(mesure−moyenne)/max(écart-type, plancher de bruit). La fenêtre conserve les dernières mesures acceptées. Limites : dérive durable et anomalies initiales. Données synthétiques.

## Lancer le prototype

Python 3.10+ ; aucune dépendance externe.

```bash
python main.py
python -m unittest -v
```

## Travail personnel à réaliser

Comparer les seuils et mesurer faux positifs et faux négatifs.

Documenter les expériences, modifications, résultats et limites effectivement observés.

## Provenance

Prototype pédagogique initial généré avec ChatGPT. Aucun essai sur matériel réel ni travail personnel déjà réalisé n'est revendiqué.
