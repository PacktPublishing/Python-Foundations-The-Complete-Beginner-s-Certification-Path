# Create a to-do manager

tasks = []

while True:
    print('-----To-do list menu------')
    print('1. View tasks')
    print('2. Add task')
    print('3. Mark a task as complete')
    print('4. Exit')

    choice = input('Enter your choice (1-4): ')

    if choice == '1':
        if not tasks:
            print ('No Tasks found')

        else:
            for i in range(len(tasks)):
                status = 'Done' if tasks[i]['done'] else 'Not Done'
                print (i+1, '.', tasks[i]['name'], '-', status)

    elif choice == '2':
        name = input('Enter task name: ')
        task = {'name': name, 'done': False}

        tasks.append(task)
        print ('Task Added')

    elif choice == '3':
        if not tasks:
            print('No tasks to check or mark')

        else:
            for i in range(len(tasks)):
                print( i+1, '.', tasks[i]['name'])

            num = input('Enter task number for status change to complete: ')
            num = int(num)

            if  1 <= num <= len(tasks):
                tasks[num - 1]['done'] = True
            else:
                print('Invalid Number')

    elif choice == '4':
        break

    else:
        print('Invalid choice, please look at the menu')