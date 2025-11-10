## Build a simple grocery app using lists
## Ask user for the items and add to list
## Do not add duplicate items

grocery_list = []

print('Please enter your groceries in a list')
while True:
    print('')
    print()
    new_item = input('Enter the item in the grocery list, To exit, please type "Exit": ')

    if new_item == 'Exit':
        break

    if grocery_list.count(new_item) > 0:
        print ('Item already added to list')
        continue

    grocery_list.append(new_item)

print()
print('Your grocery list:')
for i in range(len(grocery_list)):
    print(i+1, '.',  grocery_list[i])