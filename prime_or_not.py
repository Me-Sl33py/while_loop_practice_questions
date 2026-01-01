while True:
    user_num = input("Enter a number to check prime or 'exit' to stop: ")
    
    if user_num.lower() == 'exit':
        break
    
    elif user_num.isdigit():
        num = int(user_num)
        
        if num <= 1:
            print("Not prime")
        else:
            i = 2
            while i < num:
                if num % i == 0:
                    print("It is not prime")
                    break
                i += 1
            else:
                print("It is prime")
                
    else:
        print("Please enter properly")
