#ROCK,PAPER&SCISSOR
import sys
import random
def rps():
    game_count=0
    player_wins=0
    computer_wins=0
    tie_game=0
    def play_rps():
            player = int(input("Welcome to Rock🪨 ,Paper📃 & Scissors✂️>\n1 for Rock🪨,\n2 for Paper📃,\n3 for Scissors✂️ \n4 to end the game🏁 : "))
            computer = random.randint(1, 3)
            choices = {1: "ROCK🪨", 2: "PAPER📃", 3: "SCISSORS✂️"}
            def game_stats():
                #nonlocal game_count
                #game_count+=1
                print(f"Games played :{game_count}")
                print(f"Games tied :{tie_game}")
                print(f"Games won by player :{player_wins}")
                print(f"Games won by computer :{computer_wins}\n")
            def game_winner(player,computer):
                nonlocal player_wins
                nonlocal computer_wins
                nonlocal tie_game
                if player == 4:
                    print("\nThank You for playing!")
                    game_stats()
                    return None
                if player not in (1, 2, 3):
                    print("Invalid choice! Please choose either 1, 2, or 3!")
                    return play_rps()
                print(f"player choice : {choices[player]}")
                print(f"computer choice : {choices[computer]}")
                if player == computer:
                    tie_game += 1
                    return "Tie Game👔\n"
                    #sys.exit(0)
                elif player == 1 and computer == 3:
                    player_wins += 1
                    return "You Win!🏆\n"
                elif player == 2 and computer == 1:
                    player_wins += 1
                    return "You Win!🏆\n"
                elif player == 3 and computer == 2:
                    player_wins += 1
                    return "You Win!🏆\n"
                else:
                    computer_wins += 1
                    return "You Lose!😔\n"
            game_result = game_winner(player,computer)
            if game_result is None:
                return None
            nonlocal game_count
            game_count += 1
            print(game_result)
            game_stats()
            return play_rps()

    return play_rps

def play_game1():
    play_game = rps()
    play_game()
if __name__=="__main__":
    play_game1()