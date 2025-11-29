from task_manager import TaskManager
class TodoApp:
    def __init__(self):
        # Create an instance of TaskManager
        self.manager = TaskManager()

    def run(self):
        # Main loop to keep the app running
        while True:
            user_action = input("Enter a command (add, view, remove, exit): ")

            if user_action == "add":
                self.manager.add_task()
            elif user_action == "view":
                self.manager.view_tasks()
            elif user_action == "remove":
                self.manager.remove_task()
            elif user_action == "exit":
                print("Exiting the program.")
                break
            else:
                print("Invalid command.")


