class TaskManager:
    def __init__(self):
        self.task_list = []  # List of tasks, each a dict with 'description' and 'status'

    def add_task(self, description: str):
        self.task_list.append({'description': description, 'status': 'Pending'})
        print("Task added successfully.")

    def view_tasks(self):
        if not self.task_list:
            print("No tasks available.")
            return
        for i, task in enumerate(self.task_list, start=1):
            print(f"{i}. {task['description']} - {task['status']}")

    def mark_completed(self, index: int):
        if 1 <= index <= len(self.task_list):
            self.task_list[index - 1]['status'] = 'Completed'
            print("Task marked as completed.")
        else:
            print("Invalid task number.")

    def delete_task(self, index: int):
        if 1 <= index <= len(self.task_list):
            del self.task_list[index - 1]
            print("Task deleted successfully.")
        else:
            print("Invalid task number.")

def main_menu():
    manager = TaskManager()
    while True:
        print("\nTo-Do List Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        try:
            choice = int(input("Enter choice: "))
            if choice == 1:
                description = input("Enter task description: ")
                manager.add_task(description)
            elif choice == 2:
                manager.view_tasks()
            elif choice == 3:
                index = int(input("Enter task number to mark completed: "))
                manager.mark_completed(index)
            elif choice == 4:
                index = int(input("Enter task number to delete: "))
                manager.delete_task(index)
            elif choice == 5:
                print("Exiting...")
                break
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

if __name__ == "__main__":
    main_menu()
