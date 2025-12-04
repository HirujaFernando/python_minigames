import cowsay
from random import choice
# for more creatures visit "pypi.org" and search cowsay.

x = input("Who is heads?\n").strip().title()
y = input("Who is tales\n").strip().title()
cowsay.tux(f"Hello, {x} and {y}")

print(cowsay.cow(choice(["heads", "tales"])))
cowsay.milk("Hope you enjoyed. Thank you for coming!")
cowsay.trex("BYE!!!")
