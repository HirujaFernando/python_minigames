import random
a = random.randint(1, 6)
b = random.randint(1, 6)
print(a,",",b)

if a > b:
    print("You lose.")
elif a < b:
    print("You won.")
else:
    print("Draw.")