# projet-git-G3-bibliotheque
# Projet Bibliothèque

## 1. Présentation

Le projet Bibliothèque est une application développée en Python permettant de gérer les différentes opérations d'une bibliothèque.

## 2. Fonctionnalités

Le projet prévoit plusieurs fonctionnalités :

- Gestion du catalogue des livres.
- Gestion des adhérents.
- Gestion des emprunts.
- Gestion des retours.
- Détection des retards et calcul des pénalités.
- Sauvegarde des données.

## 3. Technologies utilisées

- Python
- Git
- GitHub
- JSON pour le stockage des données

## 4. Organisation du projet

```text
projet-git-G3-bibliotheque/
│
├── modules/
│   ├── __init__.py
│   └── emprunts.py
│
├── docs/
│   └── conflit.md
│
├── stockage.py
├── main.py
├── README.md
└── CONTRIBUTIONS.md
```

## 5. Installation et exécution

1. Cloner le dépôt GitHub.
2. Ouvrir le dossier du projet.
3. Vérifier que Python est installé.
4. Exécuter le programme depuis le dossier principal.

## 6. Collaboration

Le projet est réalisé en équipe à l'aide de Git et GitHub.

Chaque membre travaille sur une branche dédiée à ses responsabilités. Les modifications sont proposées à travers des Pull Requests.
# Gestion de Bibliothèque Universitaire (Groupe 3)

Application console en Python pour gérer le catalogue de livres, les adhérents et les emprunts d'une bibliothèque.

## Structure du projet
- `src/main.py` : Menu principal de l'application
- `src/module_a.py` : Gestion du catalogue de livres (Membre A)
- `src/stockage.py` : Sauvegarde et chargement des données JSON
- `data/bibliotheque.json` : Base de données locale

## Lancement
```bash
python src/main.py
```
