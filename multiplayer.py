import pyxel

def update():
    pass

def draw():
    pyxel.cls(0)

    pyxel.text(100, 30, "PONG", 7)
    pyxel.text(91, 90, "MULTIPLAYER", 11)

    pyxel.text(75, 170, "MODE IN DEVELOPMENT", 6)

    if pyxel.btnp(pyxel.KEY_ESCAPE):
        return "menu"