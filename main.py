import pyxel
import menu
import solo
import multiplayer
import training

pyxel.init(1350, 700, title="PONG")  # Initialisation de la fenêtre

game_state = "menu"

def update():
    global game_state

    if game_state == "menu":
        result = menu.update()

        if result == "solo":
            game_state = "solo"

        elif result == "multiplayer":
            game_state = "multiplayer"

        elif result == "training":
            game_state = "training"

    elif game_state == "solo":
        solo.update()

    elif game_state == "multiplayer":
        multiplayer.update()

    elif game_state == "training":
        training.update()


def draw():
    if game_state == "menu":
        menu.draw()

    elif game_state == "solo":
        solo.draw()

    elif game_state == "multiplayer":
        multiplayer.draw()

    elif game_state == "training":
        training.draw()


pyxel.run(update, draw)