from task import Task

tasks = []

while True:
    print("\nTask Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = input ("Choose an option: ")

    if choice == "1":
        title = input("Enter task title: ")

        new_task = Task(title)

        tasks.append(new_task)

        print("Task added!")
    
    elif choice == "2":
        if len (tasks) == 0:
            print("No tasks available.")
        else:
            for index, task in enumerate(tasks):
                print(f"{index + 1}. ", end="")
                task.display_tasks()
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for index, task in enumerate(tasks):
                print(f"{index + 1}. ", end="")
                task.display_task()
            task_number = int(input("Enter task number to complete: "))

            tasks[task_number - 1].complete_task()

            print("Task completed!")
    elif choice == "4":
        print("Goobye!")
        break

    else:

        print("Invalid option.")