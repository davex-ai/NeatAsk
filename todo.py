import json


class Task:
    def __init__(self, task_id, title, priority):
        self.id = task_id
        self.title = title
        self.priority = priority
        self.completed = False

    def __repr__(self):
        status = "✔" if self.completed else "✘"
        return f"[{self.id}] {self.title} (P{self.priority}) {status}"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data):
        task = Task(data["id"], data["title"], data["priority"])
        task.completed = data["completed"]
        return task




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
        with open(filename, 'w') as f:
            data = {"next_id": self.next_id, "tasks": [task.to_dict() for task in self.tasks.values()]}
            json.dump(data, f, indent=4)

    def load_from_file(self, filename):
        try:
            with open(filename, 'r') as file:
                data_dict = json.load(file)

                self.tasks = {}
                for task_data in data_dict["tasks"]:
                    task = Task.from_dict(task_data)

            print(f"Loaded data: {data_dict}")
            print(f"Type of data: {type(data_dict)}")

        except FileNotFoundError:
            print("Error: The file 'data.json' was not found.")
        except json.JSONDecodeError:
            print("Error: Could not decode JSON from the file. Check for invalid syntax.")



