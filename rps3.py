import sys
import random
from enum import Enum

def play_rps():
    class RPS(Enum):
        ROCK = 1
        PAPER = 2
        SCISSOR = 3

    playerchoice = input("\nenter...\n1 for rock,\n2 for paper, or \n3 for scissor:\n\n")

    if playerchoice not in ["1","2","3"]:
        print("you must enter 1,2, or 3.")
        return play_rps()     
    
    player = int(playerchoice)

    computerchoice = random.choice("123")
    computer = int(computerchoice)
    print("\nyou chose " + str(RPS(player)).replace('RPS.', '') + ".")
    print("python chose " + str(RPS(computer)).replace('RPS.', '') + ".")
    print(" ")

    if player == 1 and computer == 3:
        print("you win🥳!")
    elif player == 2 and computer == 1:
        print("you win🥳!")
    elif player == 3 and computer == 2:
        print("you win🥳!")
    elif player == computer:
        print("tie game😲!")
    else:
        print("python wins🤬!")

    print("\nplay again?")

    while True:
        playagain = input("\nplay again?\ny for yes\nq to quit\n")
        if playagain.lower() not in ["y","q"]:
            continue
        else:
            break

    if playagain.lower() == "y":
        return play_rps()
    else:
        print("\n🥳🍾")
        print("thank you for playing\n")
        sys.exit("bye 👋👋👋")


play_rps()