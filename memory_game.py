from random import randint
import threading
from time import time

height = randint(0,10)
for i in range(height):
    for j in range(5):
        print("#", end="")
    print()

while True:
    print("\nHow many bricks tall is this?")
    try:
        user = int(input("> "))
        break
    except ValueError:
        print("Please enter a whole number!")

if user == height:
    print("Correct!")
else:
    print("Incorrect!")