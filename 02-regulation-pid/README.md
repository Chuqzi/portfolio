# Simulateur de régulation PID

## Modèle scientifique et limites

Modèle du premier ordre dy/dt=(u-y)/tau, discrétisé par Euler. Commande saturée et protection de l'intégrale. Les paramètres sont normalisés et non validés sur un moteur réel.

## Lancer le prototype

Python 3.10+ ; aucune dépendance externe.

```bash
python main.py
python -m unittest -v
```

## Travail personnel à réaliser

Comparer trois gains PID, tracer les CSV et interpréter les compromis entre dépassement et rapidité.

Documenter les expériences, modifications, résultats et limites effectivement observés.

## Provenance

Prototype pédagogique initial généré avec ChatGPT. Aucun essai sur matériel réel ni travail personnel déjà réalisé n'est revendiqué.
