# PONG

Jeu Pong en Python, dans une fenêtre Pyxel de 1350×700 pixels intitulée « PONG ». Le menu propose quatre entrées. Seul le mode solo est jouable : une raquette à gauche renvoie une balle, et le score augmente de 1 à chaque renvoi. Si la balle sort par la gauche, la raquette, la balle et le score reviennent à leur position de départ. Les écrans multiplayer et settings affichent « MODE IN DEVELOPMENT ».

## Prérequis

- Python 3. Les fichiers de `__pycache__` sont des bytecode CPython 3.13 (`*.cpython-313.pyc`).
- [Pyxel](https://github.com/kitao/pyxel), seule bibliothèque externe importée (`import pyxel` dans `main.py`, `menu.py`, `solo.py`, `multiplayer.py` et `settings.py`). Aucune version n’est indiquée dans le dépôt.
- `random`, module de la bibliothèque standard, utilisé par `solo.py`.

Il n’y a pas de `requirements.txt`. `pylibraries.py` n’est importé nulle part : c’est le texte d’un `pyproject.toml` pour un projet nommé « ma-biblio » (`requires-python = ">=3.8"`, `dependencies = []`).

## Installation et lancement

Depuis la racine du dépôt :

```bash
pip install pyxel
python main.py
```

`main.py` ouvre la fenêtre avec `pyxel.init(1350, 700, title="PONG")`, puis démarre la boucle avec `pyxel.run(update, draw)`.

`environnement.html` n’est pas une page web. Il contient uniquement ces trois lignes, que le jeu n’exécute pas :

```text
pyxel package . main.py
pyxel app2html Project-pong.pyxapp
python -m http.server 8000
```

## Contrôles

Les touches ci-dessous sont celles lues dans le code.

### Menu (`menu.py`)

La sélection commence à 0, donc sur SOLO. L’ordre affiché est : SOLO, MULTIPLAYER, TRAINING, SETTINGS.

| Touche | Effet |
| --- | --- |
| Flèche haut (`KEY_UP`) | Entrée précédente, en boucle. |
| Flèche bas (`KEY_DOWN`) | Entrée suivante, en boucle. |
| Entrée (`KEY_RETURN`) | Valide la sélection. |

Valeurs renvoyées à `main.py` : SOLO → `"solo"`, MULTIPLAYER → `"multiplayer"`, TRAINING → `"training"`, SETTINGS → `"settings"`. `main.py` change d’écran pour `"solo"`, `"multiplayer"` et `"settings"`. La valeur `"training"` n’y est pas traitée : l’écran reste le menu.

`menu.draw` prévoit les textes « UP/DOWN : SELECT » et « ENTER : PLAY », après trois `return` (`return y`, `return mode`, `return i`). Ces deux textes ne sont donc pas dessinés. `menu.draw` n’appelle pas `pyxel.cls`.

### Solo

La raquette est un rectangle 20×100. La balle est un cercle de rayon 10, placé au départ en `(675, 350)`, avec une vitesse horizontale `v_a` et une vitesse verticale `v_b` tirées chacune au hasard parmi `-5` et `5`.

| Touche | Effet |
| --- | --- |
| Flèche haut (`KEY_UP`), maintenue (`pyxel.btn`) | `y` diminue de 20 à chaque `solo.update`, sans passer sous 0. |
| Flèche bas (`KEY_DOWN`), maintenue | `y` augmente de 20, sans dépasser 600. Les deux flèches sont liées par un `elif` : si haut est pressé, bas n’est pas lu dans la même frame. |
| `P` (`KEY_P`), dans `main.py` | `game_state` repasse à `"menu"`. Le texte dessiné est « Press P to pause ». |
| `R` (`KEY_R`), dans `main.py` | Appelle `solo.quit()` puis repasse à `"menu"`. Le texte dessiné est « Press R to go back to menu ». |

`solo.quit()` ne fait qu’un `pyxel.cls(0)`. `solo.reset()`, appelé quand la balle a une abscisse négative, remet `x`, `y`, `a`, `b` et `score` à leurs valeurs initiales, et laisse `v_a` et `v_b` inchangés.

Dans `main.py`, le `else` qui appelle `solo.update()` est rattaché au test de `KEY_R`. La frame où `R` est pressée ne met pas le solo à jour. La frame où seul `P` est pressé met encore `solo.update()` à jour.

### Multiplayer et settings

`update` est vide dans les deux modules. `draw` efface l’écran et écrit « PONG », le nom du mode, puis « MODE IN DEVELOPMENT ».

`KEY_ESCAPE` est lue dans `draw`. Si elle vient d’être pressée, `draw` renvoie `"menu"`. `main.py` ignore ce retour, et `update` ne lit aucune touche : Échap ne quitte pas ces écrans.

## Structure des fichiers

| Fichier | Rôle |
| --- | --- |
| `main.py` | Fenêtre, états `menu`, `solo`, `multiplayer`, `settings`, boucle `update` / `draw`. |
| `menu.py` | Liste des quatre modes et lecture des flèches et d’Entrée. |
| `solo.py` | Raquette, balle, score, `reset()` et `quit()`. |
| `multiplayer.py` | Écran « MODE IN DEVELOPMENT ». |
| `settings.py` | Écran « MODE IN DEVELOPMENT ». |
| `pylibraries.py` | Texte de `pyproject.toml`, non importé par le jeu. |
| `environnement.html` | Trois commandes en texte brut (paquet Pyxel, export HTML, serveur HTTP). |
| `README.md` | Ce fichier. |
| `__pycache__/` | Bytecode versionné. `training.cpython-313.pyc` et `single_player_pong.cpython-313.pyc` n’ont pas de `.py` correspondant à la racine. |

## Améliorations possibles

1. **Modes encore vides.** Faire quelque chose de l’entrée TRAINING : `menu.py` renvoie `"training"`, et `main.py` ne branche pas cet état. Remplacer le texte « MODE IN DEVELOPMENT » de `multiplayer.py` et `settings.py` par un vrai second joueur et de vrais réglages (`update` y est vide).
2. **Retour au menu.** Lire `KEY_ESCAPE` dans `update` de `multiplayer.py` et `settings.py`, et faire utiliser à `main.py` le `"menu"` renvoyé, pour pouvoir quitter ces écrans.
3. **Solo et aide du menu.** Dans `solo.reset()`, réinitialiser aussi `v_a` et `v_b` : aujourd’hui une balle sortie à gauche repart avec la vitesse de l’échange précédent. La collision raquette (`a < 30` et `b` entre `y` et `y + 110`, alors que le rectangle fait 100 de haut) peut s’appliquer plusieurs frames de suite et inverser `v_a` à chaque fois. Dans `menu.draw`, retirer les trois `return` qui précèdent « UP/DOWN : SELECT » et « ENTER : PLAY », et effacer l’écran avant de dessiner le menu.
