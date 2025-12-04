from turtle import *
from random import randint
from time import sleep

bgcolor("black")
hideturtle()
width(4)
speed('fastest')

def balloon():
    color("red")
    penup()
    goto(randint(-500, 500), randint(-500, 500))
    pendown()
    begin_poly()
    circle(40)
    end_poly()

def pop():
    get_poly()
    clear()

balloon()
# game loop
while True:
    if onscreenclick(pop()):
        balloon()
    sleep(0.3)