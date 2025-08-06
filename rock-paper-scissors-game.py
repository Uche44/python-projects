import random

emojis = {'r': '🌑', 'p': '📄', 's': '✂️'}
choices = ('r', 'p', 's')


while True:

    player_choice = str(input('Rock, Paper or Scissors (r/p/s)?')).lower()

    if player_choice not in choices:
        print('invalid choice')

    computer_choice = random.choice(choices)

    if player_choice == computer_choice:
        print(f'you chose {emojis[player_choice]}. You won')
        print(f'computer chose {emojis[computer_choice]}. computer lost')








