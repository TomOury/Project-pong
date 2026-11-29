import pyxel

selected_mode = 0

MODES = ["SOLO", "MULTIPLAYER", "TRAINING", "SETTINGS"]

def update():
    global selected_mode

    if pyxel.btnp(pyxel.KEY_UP):
        selected_mode = (selected_mode - 1) % len(MODES)

    if pyxel.btnp(pyxel.KEY_DOWN):
        selected_mode = (selected_mode + 1) % len(MODES)

    if pyxel.btnp(pyxel.KEY_RETURN):

        if selected_mode == 0:
            return "solo"

        elif selected_mode == 1:
            return "multiplayer"

        elif selected_mode == 2:
            return "training"

        elif selected_mode == 3:
            return "settings"

    return None


def draw():
    # Titre
    pyxel.text(650, 150, "PONG", 7)

    # Position des modes
    for i, mode in enumerate(MODES):
        y = 300 + i * 40

        if i == selected_mode:
            pyxel.rect(550, y - 5, 250, 25, 1)
            pyxel.text(570, y, "> " + mode, 7)
        else:
            pyxel.rect(550, y - 5, 250, 25, 1)            
            pyxel.text(570, y, mode, 6)
    return y
    return mode
    return i
    # Instructions
    pyxel.text(550, 620, "UP/DOWN : SELECT", 7)
    pyxel.text(550, 640, "ENTER : PLAY", 7)
