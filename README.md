# Task Manager CLI

A simple command-line task manager written in Python. This project allows users to add, complete, list, and save tasks, with persistent storage in a JSON file.

## Features

- Add new tasks with a title and priority.
- Mark tasks as completed.
- List tasks, sortable by priority, creation date, or completion status.
- Persistent storage using a JSON file (`tasks.json`).
- Simple CLI interface.

## Project Structure

```
cli.py                  # Command-line interface logic
main.py                 # Entry point for running the CLI
manager/
  task_manager.py       # Task management logic (add, complete, list, save, load)
models/
  base.py               # Task data model
storage/
  json_store.py         # JSON storage utilities
tasks.json              # Persistent storage for tasks
requirements.txt        # Project dependencies
requirements-dev.txt    # Development dependencies
.devcontainer/          # Dev container configuration for VS Code
```

## Usage

1. **Install dependencies**  
   Dependencies are installed automatically if using the provided dev container. Otherwise, run:
   ```sh
   pip3 install -r requirements.txt
   pip3 install -r requirements-dev.txt
   ```

2. **Run the application**
   ```sh
   python3 main.py
   ```

3. **CLI Options**
   - Add a task: Enter title and priority.
   - Complete a task: Enter the task ID.
   - List tasks: Choose sorting criteria (`priority`, `date`, `completed`).
   - Save and exit.

## Development

This project is ready to use in [Visual Studio Code Dev Containers](https://containers.dev/).  
The dev container includes Python 3.12, Node.js, and useful VS Code extensions.

## File References

- Task model: [`models.base.Task`](models/base.py)
- Task manager: [`manager.task_manager.TaskManager`](manager/task_manager.py)
- JSON storage: [`storage.json_store`](storage/json_store.py)
- CLI: [`cli.py`](cli.py)
- Entry point: [`main.py`](main.py)

##
