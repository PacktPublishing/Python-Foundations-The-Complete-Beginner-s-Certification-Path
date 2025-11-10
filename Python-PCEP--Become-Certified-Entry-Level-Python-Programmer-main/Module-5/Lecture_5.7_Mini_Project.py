# Create a number guessing game

secret_num = 12

while True:
    user_num = input('Guess the number between 0 and 20: ')
    user_num = int(user_num)

    if user_num == secret_num:
        print ('Congratulations! you guessed the number which was ', secret_num)
        break

    elif user_num < secret_num:
        print ('Secret number is higher')
    
    else:
        print ('Secret number is lower')
