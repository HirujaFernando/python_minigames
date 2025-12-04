import turtle
from random import choice, randint
import emoji
from winsound import Beep

turtle.bgcolor("black")
turtle.hideturtle()
point = turtle.Screen()

def shapes(x, y):
    turtle.penup()
    turtle.teleport(x, y)
    turtle.color(choice(["blue", "red", "green", "yellow", "pink", "purple"]))
    turtle.pendown()
    a = emoji.emojize(choice([":thumbs_up:", ":cat:", ":red_heart:", ":ribbon:"]))
    turtle.write(a, font=("arial", randint(1, 250),"bold"))
    Beep(2000, 200)

point.onclick(shapes)
turtle.done()
