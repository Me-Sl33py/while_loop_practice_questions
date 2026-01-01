from random import *

a = randrange(1,31)
b = randrange(1,31)

while True:
    # print(a,b)
    user_guess = input('guess the multipied number, 2 number between 1-30, or \'stop\' : ').lower()
    if user_guess.isdigit():
        if int(user_guess) == a*b:
            print('correct!')
            a = randrange(1,31)
            b = randrange(1,31)
        else:
            print("Incorrect, try again.")
    elif user_guess == 'stop':
        break
    else :
        print('enter properly')