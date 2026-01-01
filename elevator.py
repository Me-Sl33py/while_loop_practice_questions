floor = 1
while True:
    user_wants = input('Enter a floor number to want to go : ')
    if user_wants.isdigit():
        if int(user_wants) == 0:
            print('goodbye')
            break
        elif floor == int(user_wants):
            print('You are already here')
        elif floor < int(user_wants):
            print('going up')
            floor = int(user_wants)
        elif floor > int(user_wants):
            print('going down')
            floor = int(user_wants)
    else:
        print('enter a proper number')

