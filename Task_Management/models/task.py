class Task:
    def __init__(self, title, description, due_datetime, priority, status="Pending"):
        self.title = title
        self.description = description
        self.due_datetime = due_datetime
        self.priority = priority
        self.status = status
