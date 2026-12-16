#adding a global scope variable
#changing the code to a function inside a function
#ROCK,PAPER&SCISSOR VERSION 4
import sys
import random
game_count=0
def play_rps():
        player = int(input("Welcome to Rock🪨 ,Paper📃 & Scissors✂️>\n1 for Rock🪨,\n2 for Paper📃,\n3 for Scissors✂️ \n4 to end the game🏁 : "))
        computer = random.randint(1, 3)
        choices = {1: "ROCK🪨", 2: "PAPER📃", 3: "SCISSORS✂️"}
        def game_winner(player,computer):
            if player == 4:
                print("\nThank You for playing!")
                sys.exit(0)
            if player not in (1, 2, 3):
                print("Invalid choice! Please choose either 1, 2, or 3!")
                return play_rps()
            print(f"player choice : {choices[player]}")
            print(f"computer choice : {choices[computer]}")
            if player == computer:
               return "Tie Game👔\n"
                #sys.exit(0)
            elif player == 1 and computer == 3:
               return "You Win!🏆\n"
            elif player == 2 and computer == 1:
               return "You Win!🏆\n"
            elif player == 3 and computer == 2:
               return "You Win!🏆\n"
            else:
                return "You Lose!😔\n"
        game_result = game_winner(player,computer)
        print(game_result)
        global game_count
        game_count+=1
        print(f"\nGames played :{game_count}")
        return play_rps()
play_rps()