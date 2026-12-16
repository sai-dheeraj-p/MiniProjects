#ROCK,PAPER&SCISSOR VERSION 3
import sys
import random
def play_rps():
        player = int(input("Welcome to Rock🪨 ,Paper📃 & Scissors✂️>\n1 for Rock🪨,\n2 for Paper📃,\n3 for Scissors✂️ \n4 to end the game🏁 : "))
        computer = random.randint(1, 3)
        choices = {1: "ROCK🪨", 2: "PAPER📃", 3: "SCISSORS✂️"}
        if player == 4:
            print("\nThank You for playing!")
            sys.exit(0)
        if player not in (1, 2, 3):
            print("Invalid choice! Please choose either 1, 2, or 3!")
            return play_rps()
        print(f"player choice : {choices[player]}")
        print(f"computer choice : {choices[computer]}")
        if player == computer:
            print("Tie Game👔\n")
            #sys.exit(0)
        elif player == 1 and computer == 3:
            print("You Win!🏆\n")
        elif player == 2 and computer == 1:
            print("You Win!🏆\n")
        elif player == 3 and computer == 2:
            print("You Win!🏆\n")
        else:
            print("You Lose!😔\n")
        #player = int(input("Play again?>\n1 for Rock🪨,\n2 for Paper📃,\n3 for Scissors✂️ \n4 to end the game🏁 : "))
        return play_rps()
rps= play_rps()