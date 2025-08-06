# ToDo List with file-based storage using open()
def load_tasks(filename):
    try:
        with open(filename, 'r') as file:
            tasks = file.readlines()
        return [task.strip() for task in tasks]
    except FileNotFoundError:
        return []

def save_tasks(filename, tasks):
    with open(filename, 'w') as file:
        for task in tasks:
            file.write(task + '\n')

def add_task(filename):
    task = input("Enter the task to add: ")
    tasks = load_tasks(filename)
    tasks.append(task)
    save_tasks(filename, tasks)
    print("Task added successfully.\n")

def remove_task(filename):
    tasks = load_tasks(filename)
    if not tasks:
        print("No tasks to remove.\n")
        return

    view_tasks(filename)
    try:
        index = int(input("Enter the task number to remove: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            save_tasks(filename, tasks)
            print(f"Task '{removed}' removed successfully.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def view_tasks(filename):
    tasks = load_tasks(filename)
    if not tasks:
        print("No tasks found.\n")
    else:
        print("\nTo-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print()

def main():
    filename = "Todo.txt"
    while True:
        print("==== TO-DO LIST MENU ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")
        print()

        if choice == '1':
            view_tasks(filename)
        elif choice == '2':
            add_task(filename)
        elif choice == '3':
            remove_task(filename)
        elif choice == '4':
            print("Exiting the To-Do List program.")
            break
        else:
            print("Invalid choice. Please enter 1-4.\n")

if __name__ == "__main__":
    main()
