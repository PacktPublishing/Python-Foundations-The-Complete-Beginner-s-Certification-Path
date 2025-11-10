## Create a contact book using dictionaries

contact_book = {}

print('----------Contact book------')
while True:
    print ('1. Add a new contact')
    print ('2. Find a contact')
    print ('3. Exit')

    choice = input('Please enter your choice: ')

    if choice == '1':
        name = input('Enter the name: ')
        number = input('Enter the number: ')

        contact_book[name] = number

        print('Added to the contact book')

    elif choice == '2':
        name = input('Enter the name: ')
        if name not in contact_book:
            print('It does not exist')

        else:
            print ('Number is ', contact_book[name])

    elif choice == '3':
        break

    else:
        print('Wrong choice, please choose only from the options')

print(contact_book)