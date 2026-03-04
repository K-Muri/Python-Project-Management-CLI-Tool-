from datetime import datetime

class Project:
    all_projects = []
    id_counter = 1

    def __init__(self, title, description, due_date, user):
        self.id = Project.id_counter
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user = user
        self.tasks = []
        Project.id_counter += 1
        Project.all_projects.append(self)
        user.add_project(self)

    def add_task(self, task):
        self.tasks.append(task)

    def get_tasks(self, status=None):
        if status:
            return [t for t in self.tasks if t.status == status]
        return self.tasks

    def __repr__(self):
        return f"Project({self.id}: {self.title}, due: {self.due_date})"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date.isoformat() if isinstance(self.due_date, datetime) else self.due_date,
            "user_id": self.user.id,
            "tasks": [t.id for t in self.tasks]
        }