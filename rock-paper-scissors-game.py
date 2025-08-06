import random

ROCK = 'r'
PAPER = 'p'
SCISSORS = 's'

emojis = {ROCK: '🌑', PAPER: '📄', SCISSORS: '✂️'}
choices = tuple(emojis.keys())

# get user choice function
def get_user_choice():
    while True:
        player_choice = input('Rock, Paper or Scissors (r/p/s)?').lower()

        if player_choice in choices:
            return player_choice

        else:
            print('invalid choice')    
          
def determine_winner(user_choice, computer_choice):

    if user_choice == computer_choice:
        print(f'you chose {emojis[user_choice]} and computer chose {emojis[computer_choice]}. Its a tie')
    elif (
        (user_choice == ROCK and computer_choice == SCISSORS) or 
        (user_choice == PAPER and computer_choice == ROCK) or
        (user_choice == SCISSORS and computer_choice == PAPER)
    ):
        print(f'you chose {emojis[user_choice]}. You won')
        print(f'computer chose {emojis[computer_choice]}. computer lost')
    else:
        print(f'you chose {emojis[user_choice]}. You lost')
        print(f'computer chose {emojis[computer_choice]}. computer won')

rounds_played = 0

while True:

    user_choice = get_user_choice()


    computer_choice = random.choice(choices)

    determine_winner(user_choice, computer_choice)

    

    rounds_played += 1

    if rounds_played == 10:
        continue_game = input("Game Over. Do you want to continue? (y/n): ").lower()
        if continue_game == 'y':
            rounds_played = 0
            continue
        else:
            print("Thanks for playing!")
            break