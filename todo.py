import json
import uuid


class Task:
    def __init__(self, task_id, title, priority):
        self.id = task_id
        self.title = title
        self.priority = priority
        self.completed = False

    def __repr__(self):
        status = "✔" if self.completed else "✘"
        return f"[{self.id}] {self.title} (P{self.priority}) {status}"


class TodoManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def add_task(self, title, priority):
        if not title:
            raise ValueError("Title cannot be empty")
        if priority not in range(1, 6):
            raise ValueError("Priority must be 1–5")

        task = Task(self.next_id, title, priority)
        self.tasks[self.next_id] = task
        self.next_id += 1

    def list_tasks(self):
        return sorted(self.tasks.values(), key=lambda t: t.priority)

    def mark_complete(self, task_id):
        if task_id not in self.tasks:
            raise KeyError("Task not found")
        self.tasks[task_id].completed = True

    def delete_task(self, task_id):
        if task_id not in self.tasks:
            raise KeyError("Task not found")
        del self.tasks[task_id]

    def update_task(self, task_id, title, priority):
        if task_id not in self.tasks:
            raise KeyError("Task not found")
        if not title:
            raise ValueError("Title cannot be empty")
        if priority not in range(1, 6):
            raise ValueError("Priority must be 1–5")

        task = self.tasks[task_id]
        task.title = title
        task.priority = priority

    def save_to_file(self, filename):
        with open(filename, 'w') as json_file:
            json.dump(self.tasks, json_file, indent=4)

    def load_from_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                data_dict = json.load(file)

            print(f"Loaded data: {data_dict}")
            print(f"Type of data: {type(data_dict)}")

        except FileNotFoundError:
            print("Error: The file 'data.json' was not found.")
        except json.JSONDecodeError:
            print("Error: Could not decode JSON from the file. Check for invalid syntax.")



