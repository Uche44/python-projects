# My first number guessing game in python y'all!!!
import random

random_num = random.randint(1, 100)

player_choice = input('Do you want to play? (y/n)').lower()
while True:

    if player_choice == 'y':
        try:
            player_guess = int(input('Enter number:' ))
            if player_guess > random_num:
                print('You guessed too high')
            elif player_guess < random_num:
                print('You guessed too low')
            else:
                print('You are correct!!!')
                break
        except ValueError:
            print('Enter a valid number')
    elif player_choice == 'n':
        print('Thanks for playing')
        break
    else:
        print('Invalid choice')
        break