class Task:
    def __init__(self):
        self.id: int
        self.title: str
        self.completed: bool
        self.priority: tuple = (1, 2, 3, 4, 5)