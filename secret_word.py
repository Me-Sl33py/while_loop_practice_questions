secret_word = 'python'

while (user_input := input('guess the predefine word : ')) != 'quit':
    if user_input != secret_word:
        print('Incorrect, try again')
    else:
        print('Congratulations, you guessed the word!')
        print('enter \'quit\'  if you want to exist')