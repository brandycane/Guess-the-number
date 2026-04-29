import random

guess_num = random.randint(1, 100)

guess = int(input('Guess the number from 1 to 100: ' ))

while guess != guess_num:


    if guess > guess_num:
        print('Too high!')
    else:
        print('Too low!')
    guess = int(input('Guess Again!: ' ))

print(f'Correct! The number was {guess_num}')







