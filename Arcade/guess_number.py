#GUESS MY NUMBER
import sys
import random
def game_stat():
    player_win=0
    computer_win=0
    def guess_number():
        nonlocal player_win
        nonlocal computer_win
        player=int(input("\nGuess the number i'm thinking of ? (between 1 and 2) : \nPress 3 to end game : "))
        computer=random.randint(1,2)
        if player==3:
            print("Thanks for playing. Goodbye!")
            return None
        if player not in (1,2):
            print("You have to choose between 1 and 2")
            return guess_number()
        print(f"You choose {player}")
        print(f"The computer chose {computer}")
        if player==computer:
            player_win+=1
            print("You guessed correctly!🎉")
        else:
            computer_win+=1
            print("Not quite.😔")
        print(f"Player win % : {player_win/(player_win + computer_win)*100:.2f}%")
        print(f'Player wins : {player_win} times')
        print(f'computer wins : {computer_win} times.')
        # again=input("\nDo you want to play again? (y/n) :")
        # if again=="y" or again=="Y":
        #     guess_number()
        # else:
        #     print("Thanks for playing. Goodbye!")
        return guess_number()
    return guess_number
def play_game2():
    play_game = game_stat()
    play_game()
if __name__=="__main__":
    play_game2()