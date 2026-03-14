tasks = []

while True:
    print("\n--- TO DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add = input("Enter the task: ")
        tasks.append(add)
        print("Task added!!!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("Your Tasks:")
            for i, add in enumerate(tasks, 1):
                print(i, add)

    elif choice == "3":
        delete = int(input("Enter task number to delete: "))
        if 1 <= delete <= len(tasks):
            tasks.pop(delete- 1)
            print("Task deleted!")
        else:
            print("Invalid task number.")

    elif choice == "4":
        print("Exiting program.")
        break

    else:
        print("Invalid choice!")
