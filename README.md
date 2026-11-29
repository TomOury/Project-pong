# Project-pong

Projet pong NSI à faire individuellement (collaboration avec Eliot).

## Jouer dans le navigateur

Le jeu se lance dans un navigateur, sans installer Python ni Pyxel sur l'ordinateur.
La page est fabriquée avec les commandes déjà notées dans `environnement.html` :

```bash
pyxel package . main.py
pyxel app2html Project-pong.pyxapp
```

Le script `scripts/build_web.py` reprend ces deux commandes (Pyxel 3.0.5) et écrit la page dans `dist/index.html`. Un workflow GitHub Actions la reconstruit et la publie à chaque push sur `main`.

### Adresse du jeu

Une fois la pull request fusionnée et GitHub Pages activé :

**https://tomoury.github.io/Project-pong/**

La page charge le moteur Pyxel depuis `kitao.dev`. Il faut une connexion Internet. Le premier affichage peut prendre quelques secondes. Pyxel affiche ensuite une invite : cliquer sur l'écran (ou appuyer sur Entrée ou Espace) pour démarrer. Le navigateur l'exige avant d'autoriser le son.

### Étapes à faire dans les réglages GitHub

Ces réglages ne sont pas modifiés par la pull request. Il faut les faire à la main.

Le dépôt est aujourd'hui privé. Sur un compte GitHub gratuit, GitHub Pages ne publie que les dépôts publics. Un site Pages, une fois publié, est de toute façon accessible sur Internet, même si le dépôt est privé (un site vraiment limité aux collaborateurs demande GitHub Enterprise Cloud sur une organisation).

1. Fusionner la pull request sur `main`.
2. Rendre la publication possible :
   - compte gratuit : **Settings → General → Danger zone → Change repository visibility**, puis choisir **Public** ;
   - compte GitHub Pro : Pages peut rester sur le dépôt privé, mais l'adresse du jeu sera publique.
3. Activer la source de publication : **Settings → Pages → Build and deployment → Source**, choisir **GitHub Actions**. Le workflow est déjà dans le dépôt : ne pas en créer un autre à partir des modèles proposés.
4. Ouvrir l'onglet **Actions**. Le workflow « Publier le jeu sur GitHub Pages » part à chaque push sur `main`. S'il a échoué parce que Pages n'était pas encore activé, ouvrir la série et choisir **Re-run jobs**.
5. Quand le workflow est vert, ouvrir https://tomoury.github.io/Project-pong/

### Commandes du jeu

- Menu : flèche haut et flèche bas pour choisir, Entrée pour valider.
- Partie solo : flèche haut et flèche bas pour la raquette. `P` revient au menu. `R` revient aussi au menu.
- Les modes Multijoueur, Training et Settings sont encore en développement.

### Alternative : GitHub Codespaces

Si le dépôt reste privé et que GitHub Pages n'est pas disponible, un Codespace lance le même jeu dans le navigateur. Rien n'est installé sur l'ordinateur : Pyxel est installé dans le conteneur, puis `python -m http.server 8000` sert la page, comme dans `environnement.html`.

Un compte personnel inclut un quota Codespaces (120 heures de calcul et 15 Go de stockage par mois sur le plan gratuit). Au-delà, GitHub bloque le démarrage tant qu'aucun moyen de paiement n'est enregistré.

1. Sur la page du dépôt : **Code → Codespaces → Create codespace on main** (après la fusion). On peut aussi créer le Codespace sur la branche de la pull request pour essayer avant.
2. Attendre la fin de la création. Le conteneur installe Pyxel, construit la page et démarre le serveur sur le port 8000.
3. Un onglet s'ouvre sur le jeu. Sinon, dans le panneau **Ports**, ouvrir l'adresse locale du port **8000** (libellé Pong).

### Construire la page soi-même

Si Python 3.11 ou plus récent est déjà installé :

```bash
pip install -r requirements.txt
python scripts/build_web.py
python -m http.server 8000 --directory dist
```

Puis ouvrir http://localhost:8000/
