while True:
    age_input = input('Enter your age : or type stop to end : ')
    if age_input.isdigit():

        if int(age_input) < 18:
            print('you are minor')
        elif 18<=int(age_input)<=60:
            print('you are adult')
        elif int(age_input)>60:
            print('you are senior citizen')
    elif(age_input == 'stop'):
        break
    else:
        print('enter properly number or \'stop\'')