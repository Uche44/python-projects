# ask user if they want to play
# if user enters y
#   generate two random numbers 
#   print them
# if user enters n
#    print thank you message
#    terminate
import random

total_rolls = 0  # Counter for total rolls across all sessions

while True:
    player_choice = input('Do you want to roll the dice? (y/n):').lower()

    if player_choice == 'y':
        no_of_rolls = int(input('How many times do you want to roll the dice?:'))
        for count in range(no_of_rolls):
            die_one = random.randint(1,6)
            die_two = random.randint(1,6)
            total_rolls += 1
            print('times rolled in this session:', count + 1)
            print(f'({die_one}, {die_two})')
        print(f'Total rolls so far: {total_rolls}')
    elif player_choice == 'n':
        print(f'Thanks for playing! You rolled the dice {total_rolls} times in total.')
        break
    else:
        print('invalid choice')