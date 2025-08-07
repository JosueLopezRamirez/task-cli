from manager.task_manager import TaskManager

class CLI:
    def __init__(self):
        self.manager = TaskManager()
        self.manager.load()

    def run(self):
        while True:
            print("\n1. Add task\n2. Complete task\n3. List tasks\n4. Save and exit")
            option = input("Select an option: ")

            if option == "1":
                title = input("Title: ")
                priority = int(input("Priority (1-5): "))
                self.manager.add_task(title, priority)

            elif option == "2":
                task_id = input("ID of the task to complete: ")
                if self.manager.complete_task(task_id):
                    print("Task completed.")
                else:
                    print("Task not found.")

            elif option == "3":
                criterio = input("Sort by (priority, date, completed): ")
                tasks = self.manager.list_tasks(criterio)
                print(f"{'ID':<36} | {'Title':<20} | {'Priority':<8} | {'Date':<10} | {'Status':<8}")
                print("-" * 65)
                for t in tasks:
                    status = "✔" if t.completed else "✘"
                    print(f"{t.id:<36} | {t.title:<20} | {t.priority:<8} | {t.created_at.date()} | {status:<8}")

            elif option == "4":
                self.manager.save()
                print("Saved. Exiting...")
                break
            else:
                print("Invalid option.")
