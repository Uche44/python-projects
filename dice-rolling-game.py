# ask user if they want to play
# if user enters y
#   generate two random numbers 
#   print them
# if user enters n
#    print thank you message
#    terminate
import random

while True:
    player_choice = input('Do you want to roll the dice? (y/n):').lower()
    no_of_rolls = int(input('How many times do you want to roll the dice?:'))

    if player_choice == 'y':
        for _ in range(no_of_rolls):
            die_one = random.randint(1,6)
            die_two = random.randint(1,6)
            print(f'({die_one}, {die_two})')
    elif player_choice == 'n':
        print('Thanks for playing')
        break
    else:
        print('invalid choice')