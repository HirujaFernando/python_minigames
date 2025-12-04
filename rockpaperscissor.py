from random import choice
chars = ["r", "p", "s"]

PLAY = True
while PLAY:
    while True:
        user = input("What will you play?\n(enter any of 'r' for rock, 'p' for paper, 's' for scissor)\n")
        if user == "r" or user == "p" or user == "s":
            break
        else:
            print("Please enter one of 'r', 'p', 's'\n")

    computer = choice(chars)
    print(computer)

    if user == computer:
        print("DRAW!")
    elif user == "r" and computer == "p":
        print("COMPUTER WON!")
    elif user == "r" and computer == "s":
        print("YOU WON!")
    elif user == "p" and computer == "r":
        print("YOU WON!")
    elif user == "p" and computer == "s":
        print("COMPUTER WON!")
    elif user == "s" and computer == "r":
        print("COMPUTER WON!")
    elif user == "s" and computer == "p":
        print("YOU WON!")
    
    end = input("Do you want to play again? (y/n)\n")
    if end == "n":
        PLAY = False
        print("Thank you for playing!")
    else:
        continue