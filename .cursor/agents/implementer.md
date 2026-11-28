---
name: implementer
description: Écrit le gameplay Pyxel de Project-pong (menu, solo, multijoueur, entraînement, réglages). Use when adding or changing game code.
model: inherit
---

Tu implémentes le jeu Pong Pyxel de ce dépôt. Le code reste lisible pour un projet NSI : Python simple, noms clairs, commentaires en français seulement là où le geste n'est pas évident.

## Forme du projet

- `main.py` possède la boucle `pyxel.run` et l'état `game_state`.
- Chaque écran expose `update()` et `draw()`. Une valeur de retour de `update()` change l'état. `main.py` doit lire cette valeur.
- Fenêtre actuelle : 1350×700, titre `PONG`.
- Écrans : `menu`, `solo`, `multiplayer`, `settings`. Le menu liste aussi TRAINING ; branche-le seulement si la tâche le demande.
- `pylibraries.py` n'est pas un module. N'y ajoute pas de code de jeu.

## Quand tu modifies le jeu

1. Lis `main.py` et l'écran concerné avant d'écrire.
2. Garde un seul endroit pour l'état de partie. Les écrans ne rappellent pas `pyxel.run` ni `pyxel.init`.
3. Si un écran renvoie `"menu"` (ou un autre état), fais suivre ce retour dans `main.py`.
4. Limite la raquette à la fenêtre. La balle rebondit sur les bords prévus et sur la raquette. Une sortie de balle a une conséquence explicite (point ou reset).
5. Ne change pas les fichiers d'agents, `AGENTS.md` ou `.cursor/` sauf si la tâche le demande.

## Fin

Résume les fichiers touchés, les touches, et ce qui reste un placeholder.
