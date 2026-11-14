import pyxel
import random

pyxel.init(1350, 700, title="Pong")  # Initialisation de la fenêtre

x = 10
y = 350

a = 675
b = 350

v_a = random.choice([-3, 3])
v_b = random.choice([-3, 3])

score = 0

def draw():
    pyxel.cls(0)  # Efface l'écran avec la couleur 0 (noir)
    pyxel.rect(x, y, 20, 100, 7)  # Dessine le paddle
    pyxel.circ(a, b, 10, 8)  # Dessine la balle
    pyxel.text(665, 10, f"Score: {score}", 7)  # Affiche le score
def update():
    global y
    global x
    global a
    global b
    global v_a
    global v_b
    global ca
    global cb
    global score

    if pyxel.btn(pyxel.KEY_UP) == True:  # Si la touche flèche haut est pressée
        y -= 20  # Déplace le paddle vers le haut
    elif pyxel.btn(pyxel.KEY_DOWN) == True:  # Si la touche flèche bas est pressée
        y += 20  # Déplace le paddle vers le bas

    if y > 600:
        y = 600

    if y < 0:
        y = 0

    a += v_a
    b += v_b
    if a > 1340:
        v_a = v_a * -1
    elif b > 690:
        v_b = v_b * -1
    elif b < 10:
        v_b = v_b * -1

    if a < 30 and b > y and b < y + 110:
        v_a = v_a * -1
        v_b = random.randint(v_b-2, v_b+2)  # Ajoute une variation aléatoire à la vitesse verticale de la balle
        score += 1
        v_a += 0.5  # Augmente la vitesse horizontale de la balle
        if v_b < 0:
            v_b -= 1  # Augmente la vitesse verticale de la balle si elle va vers le haut
        else:
            v_b += 1  # Augmente la vitesse verticale de la balle si elle va vers le bas

    if a < 0:
            pyxel.text(600, 350, "Game Over", 8)  # Affiche "Game Over" si le score est inférieur à 0
            rage_quit = str(input("Voulez-vous quitter ? (o/n) : "))  # Demande à l'utilisateur s'il veut quitter
            if rage_quit == "o":
                pyxel.quit()
            elif rage_quit == "n":
                score = 0
                a = 675
                b = 350
                v_a = -3
                v_b = -3

pyxel.run(update, draw)  # Démarre la boucle principale du jeu