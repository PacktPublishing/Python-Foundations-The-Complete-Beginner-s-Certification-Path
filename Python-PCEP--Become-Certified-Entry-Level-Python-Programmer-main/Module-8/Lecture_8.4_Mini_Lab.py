## Build a simple login prompt using input and output

username = 'admin'
password = 1111   ## PIN password

while True:
    user_username = input('Enter the username: ')
    user_password = int(input('Enter the password: '))
    
    if user_username == username and user_password == password:
        print ('Login Successful')
        print (f'Welcome! {username}, greetings')
        break

    else:
        print ('Login Unsuccessful, incorrect username or password')
