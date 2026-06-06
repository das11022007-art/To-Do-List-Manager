tasks = []

while True:
    print("\n-----Task Manager-----")
    print("1. Add Task")
    print("2. Remove task")
    print("3. Show task")
    print("4. Exit")

    choice = int (input("Enter choice (1/2/3/4): "))
    if choice == 1:
        task = input("Enter task name: ")
        tasks.append(task)
    elif choice == 2:
        task = input("Enter task name to remove: ")
        if task in tasks:
            tasks.remove(task)
            print("Task removed.")
        else:
            print("Task not found.")
    elif choice == 3:
        print("Tasks:")
        for task in tasks:
            print(task) 
    elif choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")