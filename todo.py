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
        self.task = Task
        self.task_list = {}
    def add_task(self, title, priority):
        if title and priority != "" and priority in self.task.priority:
            self.task_list["Title"] = title
            self.task_list["Priority"] = priority

    def sort_tasks(self):
        return sorted(self.task_list, key=lambda task: task['Priority'])

    def list_tasks(self):
        return self.sort_tasks()

    def mark_complete(self, task_id):
        if task_id in self.task_list:
            task_id.completed == True

    def delete_task(self, task_id):
        if task_id in self.task_list:
            self.task_list.pop(task_id)



