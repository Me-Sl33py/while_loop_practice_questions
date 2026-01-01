from random import *

a = randrange(1,11)

while True:
    user_guess = int(input('enter a number : '))
    if( a ==  user_guess):
        print('correct guess')
        break
    elif a < user_guess:
        print('your guess is higher')
    elif a > user_guess:
        print('your guess in lower')
