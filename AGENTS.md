# Project-pong

Jeu Pong en Pyxel, projet NSI. Fenêtre 1350×700. Point d'entrée : `main.py`.

## Carte

| Fichier | Rôle |
| --- | --- |
| `main.py` | Boucle Pyxel et état `game_state` (`menu`, `solo`, `multiplayer`, `settings`) |
| `menu.py` | Sélection : SOLO, MULTIPLAYER, TRAINING, SETTINGS |
| `solo.py` | Partie solo : raquette, balle, score |
| `multiplayer.py` | Écran placeholder |
| `settings.py` | Écran placeholder |
| `pylibraries.py` | Fichier historique au format `pyproject.toml` (ne pas le traiter comme un module Python) |
| `environnement.html` | Commandes d'export web Pyxel et de serveur statique |

`menu.py` propose TRAINING. `main.py` ne branche pas encore cette valeur. Multijoueur et réglages affichent un écran « MODE IN DEVELOPMENT ».

## Agents de code

Grok Bot lance des Cloud Agents sur ce dépôt. Ils lisent les agents de `.cursor/agents/`. La même copie est dans `.grok/agents/` pour l'import Grok. Les deux copies restent identiques.

| Agent | Quand l'utiliser |
| --- | --- |
| `implementer` | Écrire ou modifier le gameplay Pyxel |
| `reviewer` | Relire un diff avant de le garder |
| `verifier` | Contrôler la syntaxe et la machine d'états après un changement |

Délègue l'écriture à `implementer`, puis `verifier`, puis `reviewer`. Ne lance pas `python3 main.py` dans le cloud : Pyxel ouvre une fenêtre.

## Commandes

```bash
python3 -m py_compile main.py menu.py solo.py multiplayer.py settings.py
```

Export web : suivre les trois lignes de `environnement.html` sur une machine avec affichage et Pyxel installé.

## Cursor Cloud specific instructions

- Aucun service à démarrer.
- Vérification : la commande `py_compile` ci-dessus.
- Ne pas lancer le jeu ici. `pyxel.init` a besoin d'un affichage.
- Ne pas committer `__pycache__`.
