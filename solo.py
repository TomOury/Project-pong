import pyxel
import random

x = 10
y = 350

a = 675
b = 350

v_a = random.choice([-5, 5])
v_b = random.choice([-5, 5])

score = 0

def quit():
    pyxel.cls(0)  # Efface l'écran avec la couleur 0 (noir)

def reset():
    global x, y
    global a, b
    global score
    global v_a
    global v_b
    v_a = random.choice([-5, 5])
    v_b = random.choice([-5, 5])
    x = 10
    y = 350
    a = 675
    b = 350
    score = 0

def draw():
    pyxel.cls(0)  # Efface l'écran avec la couleur 0 (noir)
    pyxel.rect(x, y, 20, 100, 7)  # Dessine le paddle
    pyxel.circ(a, b, 10, 8)  # Dessine la balle
    pyxel.text(665, 10, f"Score: {score}", 7)  # Affiche le score
    pyxel.text(10, 10, "Press P to pause", 8)  # Affiche le message pour retourner au menu
    pyxel.text(10, 25, "Press R to go back to menu", 8)  # Affiche le message pour réinitialiser le jeu
def update():
    global y
    global x
    global a
    global b
    global v_a
    global v_b
    global score

    if pyxel.btn(pyxel.KEY_UP) == True:  # Si la touche flèche haut est pressée
        y -= 20  # Déplace le paddle vers le haut
    elif pyxel.btn(pyxel.KEY_DOWN) == True:  # Si la touche flèche bas est pressée
        y += 20  # Déplace le paddle vers le bas
    elif pyxel.btn(pyxel.KEY_A) == True:    # deplacement précis, IDEE DE MON CHER COMPATRIOTE ELIOOOOOOOOOOOOOOOOOOOT
        y -= 10
    elif pyxel.btn(pyxel.KEY_D) == True:   
        y += 10
    elif pyxel.btn(pyxel.KEY_UP) == True:
        if pyxel.btn(pyxel.KEY_SHIFT):
            y -= 150
    elif pyxel.btn(pyxel.KEY_DOWN) == True:
        if pyxel.btn(pyxel.KEY_SHIFT):
            y += 150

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
        v_b = random.choice([v_b*-1, v_b])  # Ajoute une variation aléatoire à la vitesse verticale de la balle
        v_b = random.choice([v_b-3, v_b+3])  # Ajoute une variation aléatoire à la vitesse verticale de la balle
        score += 1
        v_a += 1  # Augmente la vitesse horizontale de la balle
        if v_b < 0:
            v_b -= 1  # Augmente la vitesse verticale de la balle si elle va vers le haut
        else:
            v_b += 1  # Augmente la vitesse verticale de la balle si elle va vers le bas

    if a < 0:
        reset()  # Réinitialise le jeu si la balle sort de l'écran à gauche
        
