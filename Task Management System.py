class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

    def mark_complete(self):
        self.completed = True

    def __str__(self):
        return f"{'✅' if self.completed else '❌'} {self.title}"


class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        self.tasks.append(Task(title))
        print(f"Task '{title}' added!")

    def remove_task(self, title):
        for task in self.tasks:
            if task.title == title:
                self.tasks.remove(task)
                print(f"Task '{title}' removed!")
                return
        print("Task not found.")

    def mark_task_complete(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_complete()
                print(f"Task '{title}' marked as complete!")
                return
        print("Task not found.")

    def show_tasks(self):
        if not self.tasks:
            print("No tasks in the list.")
        else:
            print("\n--- To-Do List ---")
            for task in self.tasks:
                print(task)


# ---------------- MAIN PROGRAM ----------------
todo_list = ToDoList()

while True:
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. Mark Task Complete")
    print("4. Show Tasks")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        title = input("Enter task name: ")
        todo_list.add_task(title)

    elif choice == "2":
        title = input("Enter task name to remove: ")
        todo_list.remove_task(title)

    elif choice == "3":
        title = input("Enter task name to mark complete: ")
        todo_list.mark_task_complete(title)

    elif choice == "4":
        todo_list.show_tasks()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
