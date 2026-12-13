
tasks = []

print("WELCOME TO TO-DO LIST MANAGER")

while True:

    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        task = input("Enter your task: ")
        tasks.append(task)

        print("Task added successfully!")

    elif choice == "2":

        print("\nYOUR TASKS")

        if len(tasks) == 0:
            print("No tasks available.")

        else:
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

    elif choice == "3":

        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
elif choice == "2":

    print("\nYOUR TASKS")
    print("Total Tasks:", len(tasks))
    elif choice == "2":

    print("\nYOUR TASKS")
    print("Total Tasks:", len(tasks))

    if len(tasks) == 0:
        print("No tasks available.")

    else:
        for i, task in enumerate(tasks, start=1):
            print(i, ".", task)
            print("4. Delete Task")
            elif choice == "4":

    if len(tasks) == 0:
        print("No tasks to delete.")

    else:
        for i, task in enumerate(tasks, start=1):
            print(i, ".", task)

        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number.")