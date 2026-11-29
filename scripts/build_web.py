#!/usr/bin/env python3
"""Construit la page HTML jouable du Pong.

Reprend les commandes notées dans environnement.html :

    pyxel package . main.py
    pyxel app2html Project-pong.pyxapp

Le dossier empaqueté est nommé Project-pong, pour que le fichier produit
s'appelle Project-pong.pyxapp comme dans cette note. Le nom du dossier de
travail (clone, Codespaces ou GitHub Actions) n'a donc pas d'importance.
La page est ensuite copiée dans dist/index.html.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
APP_NAME = "Project-pong"
# pylibraries.py contient un pyproject.toml, pas un module du jeu.
EXCLUDED_PY = {"pylibraries.py"}


def game_sources() -> list[Path]:
    sources = [
        path
        for path in sorted(ROOT.glob("*.py"))
        if path.name not in EXCLUDED_PY
    ]
    if not any(path.name == "main.py" for path in sources):
        sys.exit("main.py est introuvable à la racine du projet.")
    return sources


def main() -> None:
    sources = game_sources()
    with tempfile.TemporaryDirectory(prefix="pong-web-") as tmp:
        app_dir = Path(tmp) / APP_NAME
        app_dir.mkdir()
        for source in sources:
            shutil.copy2(source, app_dir / source.name)

        subprocess.run(
            [sys.executable, "-m", "pyxel", "package", ".", "main.py"],
            cwd=app_dir,
            check=True,
        )
        pyxapp = app_dir / f"{APP_NAME}.pyxapp"
        if not pyxapp.is_file():
            sys.exit(f"Export interrompu : {pyxapp.name} n'a pas été créé.")

        subprocess.run(
            [sys.executable, "-m", "pyxel", "app2html", pyxapp.name],
            cwd=app_dir,
            check=True,
        )
        html = app_dir / f"{APP_NAME}.html"
        if not html.is_file() or html.stat().st_size == 0:
            sys.exit(f"Export interrompu : {html.name} est vide ou absent.")

        text = html.read_text(encoding="utf-8")
        if "launchPyxel" not in text or "pyxel.js" not in text:
            sys.exit("La page générée ne contient pas le lanceur Pyxel.")

        DIST.mkdir(parents=True, exist_ok=True)
        destination = DIST / "index.html"
        shutil.copy2(html, destination)
        print(f"Page écrite : {destination} ({destination.stat().st_size} octets)")


if __name__ == "__main__":
    main()
