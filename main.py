import pyxel
import menu
import solo
import multiplayer
import settings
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

        elif result == "settings":
            game_state = "settings"

    elif game_state == "solo":
        if pyxel.btnp(pyxel.KEY_P):
            game_state = "menu"
        if pyxel.btnp(pyxel.KEY_R):
            solo.quit()
            game_state = "menu"
        else:
            solo.update()

    elif game_state == "multiplayer":
        multiplayer.update()

    elif game_state == "settings":
        settings.update()


def draw():
    if game_state == "menu":
        menu.draw()

    elif game_state == "solo":
        solo.draw()

    elif game_state == "multiplayer":
        multiplayer.draw()

    elif game_state == "settings":
        settings.draw()


pyxel.run(update, draw)