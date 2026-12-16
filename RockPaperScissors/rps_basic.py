#ROCK,PAPER&SCISSOR
import sys
import random
player=int(input("Welcome to Rock🪨 ,Paper📃 & Scissors✂️>\n1 for Rock🪨,\n2 for Paper📃,\n3 for Scissors✂️ : "))
computer=random.randint(1,3)
choices={1:"ROCK🪨",2:"PAPER📃",3:"SCISSORS✂️"}
if player not in (1, 2, 3):
    print("Invalid choice!")
    sys.exit(1)
print(f"player choice : {choices[player]}")
print(f"computer choice : {choices[computer]}")
if player==computer:
    print("Tie Game👔")
    sys.exit(0)
elif player==1 and computer==3:
    print("You Win!🏆")
elif player==2 and computer==1:
    print("You Win!🏆")
elif player==3 and computer==2:
    print("You Win!🏆")
else:
    print("You Lose!😔")