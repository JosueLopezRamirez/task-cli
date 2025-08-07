import json
from models.base import Task

def save_tasks(tasks, filepath):
    with open(filepath, 'w') as f:
        json.dump([t.to_dict() for t in tasks], f, indent=4)

def load_tasks(filepath):
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
            return [Task.from_dict(t) for t in data]
    except FileNotFoundError:
        return [];
