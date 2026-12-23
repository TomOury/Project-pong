# AGENTS.md

Guide pour les agents qui travaillent sur ce dépôt.

## But du projet et statut

Dépôt public de **Tom Oury** : jeu **Pong** réalisé individuellement dans le cadre du projet NSI.

Le jeu est écrit en Python avec **Pyxel 3.0.5**. La page jouable est publiée sur GitHub Pages : https://tomoury.github.io/Project-pong/

État réel du code sur `main` :

- Le menu affiche quatre modes : SOLO, MULTIPLAYER, TRAINING, SETTINGS.
- Le mode **solo** est jouable (raquette, balle, score, pause, retour au menu).
- Les modes **multiplayer** et **settings** affichent « MODE IN DEVELOPMENT ».
- Le menu peut renvoyer `"training"`, mais `main.py` ne gère pas cet état. Aucun `training.py` n’est présent à la racine ; seul un fichier compilé `training.cpython-313.pyc` est encore suivi dans `__pycache__/`.
- `pylibraries.py` contient un `pyproject.toml` (bibliothèque « ma-biblio »), pas un module du jeu. Le script de build web l’exclut.

## Architecture et structure réelle du dépôt

Langage principal : Python. Dépendance : `requirements.txt` (`pyxel==3.0.5`).

| Chemin | Rôle |
| --- | --- |
| `main.py` | Point d’entrée Pyxel, fenêtre 1350×700, bascule menu / solo / multiplayer / settings |
| `menu.py` | Menu et sélection des modes |
| `solo.py` | Mode solo |
| `multiplayer.py` | Écran « en développement » |
| `settings.py` | Écran « en développement » |
| `pylibraries.py` | Contenu `pyproject.toml`, hors jeu |
| `requirements.txt` | Dépendance Pyxel |
| `environnement.html` | Notes de commandes Pyxel (`package`, `app2html`, serveur HTTP) |
| `scripts/build_web.py` | Empaquette le jeu et écrit `dist/index.html` |
| `.devcontainer/` | Codespace Python 3.12, build web et serveur sur le port 8000 |
| `.github/workflows/pages.yml` | Build sur push, PR et dispatch ; déploiement Pages seulement depuis `main` |
| `.gitignore` | Ignore `__pycache__/`, `*.py[cod]`, `*.pyxapp`, `dist/` |
| `__pycache__/` | Fichiers `.pyc` encore versionnés malgré `.gitignore` |
| `README.md` | Titre du projet NSI et lien GitHub Pages |

## Mémoire et contexte

Ce dépôt est **public**. N’y placer aucune donnée privée, aucun secret, aucun jeton, aucun mot de passe, ni aucune information personnelle.

## Règles d’exécution pour les agents

- Créer des agents à la demande, selon les besoins réels du projet.
- Travailler sur une branche dédiée et ouvrir une pull request. Rien sur `main` sans revue. Aucun merge ni publication sans l’accord explicite de Tom.
- Définir un critère de réussite concret avant le travail, puis le vérifier avant de déclarer la tâche finie.
- Utiliser Grok Build (`grok-4.7` sur les tâches difficiles).
- Ne supprimer aucune donnée sans accord explicite. Aucun réveil automatique.
