from features.add_task import add_task
from features.view_tasks import view_tasks

tasks = []

while True:
    print("\n--- TO-DO LIST MANAGER ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task(tasks)
    elif choice == "2":
        view_tasks(tasks)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")