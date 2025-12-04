import random
x = int(input("Type a single digit.\n"))
y = random.randint(0, 9)
if x == y:
    print("You have guessed the random number!")
else:
    print("Your guess is wrong.")
print("Your guess:", x)
print("Random number:", y)
