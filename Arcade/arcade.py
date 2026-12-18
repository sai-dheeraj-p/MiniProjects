import sys
import rps
import guess_number

print("WELCOME TO ARCADE")
def arcade():
    player_choice=int(input("\nPRESS 1 TO PLAY ROCK, PAPER& SCISSORS\nPRESS 2 TO PLAY GUESS MY NUMBER\nPRESS 3 TO QUIT : "))
    if player_choice not in [1,2,3]:
        print("INVALID INPUT , please try again")
        return arcade()
    elif player_choice==3:
        print("Thank you for playing! Please visit again.")
        sys.exit()
    elif player_choice==1:
        rps.play_game1()
    elif player_choice==2:
        guess_number.play_game2()
    return arcade()
arcade()