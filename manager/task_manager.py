from models.base import Task
from storage.json_store import save_tasks, load_tasks

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, priority):
        task = Task(title, priority)
        self.tasks.append(task)

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.complete()
                return True
        return False

    def list_tasks(self, order_by="priority"):
        if order_by == "priority":
            return sorted(self.tasks, key=lambda t: t.priority)
        elif order_by == "date":
            return sorted(self.tasks, key=lambda t: t.created_at)
        elif order_by == "completed":
            return sorted(self.tasks, key=lambda t: t.completed)
        return self.tasks

    def save(self, path="tasks.json"):
        save_tasks(self.tasks, path)

    def load(self, path="tasks.json"):
        self.tasks = load_tasks(path)
