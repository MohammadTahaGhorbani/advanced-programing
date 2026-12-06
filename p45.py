import turtle
import random
import math

t = turtle.Turtle()
turtle.setup(900, 700)
t.speed(0)

noghteha = []

for i in range(20):
    a = 2 * math.pi * i / 20
    r = random.randint(120, 250)

    x = r * math.cos(a)
    y = r * math.sin(a)

    noghteha.append((x, y))

t.penup()
t.goto(noghteha[0])
t.pendown()

for noghte in noghteha[1:]:
    t.goto(noghte)

t.goto(noghteha[0])

for noghte in noghteha:
    t.penup()
    t.goto(noghte)
    t.dot(10, "red")

turtle.done()