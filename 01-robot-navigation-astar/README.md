# Navigation autonome avec A*

## Modèle scientifique et limites

A* minimise f(n)=g(n)+h(n), avec distance de Manhattan. Sur une grille à quatre voisins de coût unitaire, le chemin est optimal. Le modèle ignore la dynamique réelle et les obstacles mobiles.

## Lancer le prototype

Python 3.10+ ; aucune dépendance externe.

```bash
python main.py
python -m unittest -v
```

## Travail personnel à réaliser

Comparer A* à Dijkstra sur deux cartes et mesurer le nombre de cases explorées.

Documenter les expériences, modifications, résultats et limites effectivement observés.

## Provenance

Prototype pédagogique initial généré avec ChatGPT. Aucun essai sur matériel réel ni travail personnel déjà réalisé n'est revendiqué.
