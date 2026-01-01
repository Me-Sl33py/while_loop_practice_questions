# count=0
# while count < 3:
#     user_input = input('Enter your name : ').lower()
#     if user_input == 'good luck':
#         count+=1
#     print(count)
#     if count == 3:
#         print(f'You typed the same word {count} times.')
#         break


count = 0
while True:
    
    user_input = input('Enter your name : ').lower()
    if user_input == 'good luck':
        count+=1
    print(count)
    if count == 3:
        print(f'You typed the same word {count} times.')
        break