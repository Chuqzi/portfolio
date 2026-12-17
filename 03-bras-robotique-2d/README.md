# Cinématique d’un bras robotique 2D

## Modèle scientifique et limites

Cinématique directe : x=L1 cos(a)+L2 cos(a+b), y=L1 sin(a)+L2 sin(a+b). Al-Kashi donne cos(b)=(x²+y²−L1²−L2²)/(2 L1 L2). Le modèle ignore collisions et efforts.

## Lancer le prototype

Python 3.10+ ; aucune dépendance externe.

```bash
python main.py
python -m unittest -v
```

## Travail personnel à réaliser

Tracer une trajectoire circulaire et étudier les points inaccessibles.

Documenter les expériences, modifications, résultats et limites effectivement observés.

## Provenance

Prototype pédagogique initial généré avec ChatGPT. Aucun essai sur matériel réel ni travail personnel déjà réalisé n'est revendiqué.
