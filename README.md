# Documentation du projet

Ce fichier décrit la structure du projet `biblio` et les relations implémentées dans l'application.

## Structure du projet

- `.venv/` : Environnement virtuel
- `models/` : Définitions des modèles SQLAlchemy.
- `main.py` : Contenant le menu interactif
- `bibliotheque.db` : Fichier database SQLite

## Relations implémentées

Le projet met en place des relations entre les entités principales, par exemple :
- une relation `One-to-Many` entre `Auteur` et `Livre`.
- une relation `Many-to-Many` entre `Livre` et `Genres`.
- une relation `One-to-One` entre `Livre` et `DetailLivre`

## Objectif

Ce projet illustre l'utilisation de SQLAlchemy pour définir des modèles, des relations et gérer une base de données dans un contexte d'application de bibliothèque.
