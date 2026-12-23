# AGENTS.md

Règles `always_on` pour les sessions locales. Antigravity CLI (`agy`) charge ce fichier racine automatiquement.

## But du projet et contexte

Dépôt public de **Tom Oury** : jeu **Pong** réalisé individuellement dans le cadre du projet NSI.

Le jeu est écrit en Python avec **Pyxel 3.0.5**. Page jouable : https://tomoury.github.io/Project-pong/

État réel du code sur `main` :

- Le menu affiche quatre modes : SOLO, MULTIPLAYER, TRAINING, SETTINGS.
- Le mode **solo** est jouable (raquette, balle, score, pause, retour au menu).
- Les modes **multiplayer** et **settings** affichent « MODE IN DEVELOPMENT ».
- Le menu peut renvoyer `"training"`, mais `main.py` ne gère pas cet état. Aucun `training.py` n’est présent à la racine ; seul un fichier compilé `training.cpython-313.pyc` est encore suivi dans `__pycache__/`.
- `pylibraries.py` contient un `pyproject.toml` (bibliothèque « ma-biblio »), pas un module du jeu. Le script de build web l’exclut.
- `__pycache__/single_player_pong.cpython-313.pyc` est encore versionné ; aucun `single_player_pong.py` n’existe à la racine.

Ce dépôt est **public**. N’y placer aucune donnée privée, aucun secret, aucun jeton, aucun mot de passe, ni aucune information personnelle.

## Rôles

- **Antigravity CLI (`agy`, local)** : codeur principal. Implémentations longues, fonctionnalités et refactors, sur une branche dédiée.
- **Grok Build (cloud)** : débogage et revue. Revue de PR, chasse aux bugs, vérification du build (aucun test automatisé n’existe), correctifs ciblés.

Chaque agent reste sur son rôle. Grok Build ne prend pas en charge une implémentation longue à la place d’Antigravity. Antigravity ne merge pas et ne publie pas.

## Architecture

Langage : Python. Seule dépendance déclarée : `requirements.txt` (`pyxel==3.0.5`). CI et Codespaces utilisent Python 3.12.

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
| `scripts/build_web.py` | Empaquette les `*.py` racine sauf `pylibraries.py`, puis écrit `dist/index.html` |
| `.devcontainer/devcontainer.json` | Codespace Python 3.12, `pip install -r requirements.txt`, port 8000 |
| `.devcontainer/serve.sh` | Build web puis `python -m http.server 8000 --directory dist` |
| `.github/workflows/pages.yml` | Build sur push, PR et dispatch ; déploiement Pages seulement depuis `main` |
| `.gitignore` | Ignore `__pycache__/`, `*.py[cod]`, `*.pyxapp`, `dist/` |
| `__pycache__/` | Fichiers `.pyc` encore versionnés malgré `.gitignore` |
| `README.md` | Titre du projet NSI et lien GitHub Pages |

`main.py` importe `menu`, `solo`, `multiplayer` et `settings`. Un nouveau module de jeu à la racine est inclus automatiquement par `scripts/build_web.py`.

## Commandes vérifiées

Aucun test automatisé, aucun linter, aucun formateur, aucun `pyproject.toml` de projet, aucun `Makefile`. Ne pas inventer `pytest`, `ruff`, `flake8` ou une suite de tests.

Depuis la racine du dépôt :

```bash
python3 -m pip install -r requirements.txt
python3 -m py_compile main.py menu.py solo.py multiplayer.py settings.py scripts/build_web.py
python3 scripts/build_web.py
test -s dist/index.html && grep -q launchPyxel dist/index.html
python3 -m http.server 8000 --directory dist
```

- Installation Codespaces : `pip install -r requirements.txt` (voir `.devcontainer/devcontainer.json`).
- CI : `pip install -r requirements.txt`, puis `python scripts/build_web.py`, puis `test -s dist/index.html && grep -q launchPyxel dist/index.html`.
- Jeu local avec affichage : `python3 main.py` (nécessite Pyxel et un écran). Sans affichage, utiliser le build web.
- Codespace : `bash .devcontainer/serve.sh` construit la page et la sert sur le port 8000.
- Équivalent manuel noté dans `environnement.html` : `pyxel package . main.py`, puis `pyxel app2html Project-pong.pyxapp`, puis `python -m http.server 8000`. Préférer `scripts/build_web.py`, qui écrit `dist/index.html`.

Si la commande `python` n’existe pas, utiliser `python3`.

## Conventions pour Antigravity

- Lire les fichiers concernés avant d’éditer. Inventer aucun chemin, aucune commande, aucun résultat.
- Diffs petits et ciblés. Garder la structure actuelle (modules racine, `update` / `draw`, état dans `main.py`) sauf demande explicite.
- Ne pas refactorer, renommer ou « nettoyer » hors du besoin de la tâche.
- Ne pas ajouter `pylibraries.py` au jeu. Ne pas committer `dist/`, `*.pyxapp` ou de nouveaux `.pyc`.
- Avant de commencer : écrire un critère de réussite concret et vérifiable.
- Avant de déclarer la tâche finie : lancer `python3 -m py_compile main.py menu.py solo.py multiplayer.py settings.py scripts/build_web.py` et `python3 scripts/build_web.py`, puis `test -s dist/index.html && grep -q launchPyxel dist/index.html`. Rapporter la sortie exacte. Si une commande échoue, le dire et coller l’erreur.
- Ne supprimer aucun fichier ni aucune donnée sans accord explicite de Tom.

## Git et sécurité

- Ne jamais committer ni pousser directement sur `main`.
- Toujours travailler sur une branche de fonctionnalité ou de correctif, puis préparer une pull request.
- Aucun merge ni aucune publication (Pages, release, visibilité du dépôt) sans l’accord explicite de Tom.
- Ne jamais committer de secrets, clés d’API, jetons, mots de passe ou données personnelles.
- Grok Build relit la PR : exactitude du diff, build CI, absence de secrets, respect de ces règles.
