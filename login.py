username = 'admin'
password = '1234'
count = 3
while True:
    user_input = input('enter your user name : ')
    password_input = input('enter your password : ')

    if count == 0:
        print('your attempt is over ')
        break
    else:
        if username == user_input and password == password_input:
            print('login sucessful')
            break
        else:
            count -=1
            print(f'your password or user name is worng, attemped left {count}')