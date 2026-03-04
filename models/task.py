class Task:
    all_tasks = []
    id_counter = 1

    def __init__(self, title, project, assigned_to=None):
        self.id = Task.id_counter
        self.title = title
        self.status = "pending"
        self.project = project
        self.assigned_to = assigned_to
        Task.id_counter += 1
        Task.all_tasks.append(self)
        project.add_task(self)

    def mark_complete(self):
        self.status = "complete"

    def __repr__(self):
        return f"Task({self.id}: {self.title} - {self.status})"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "project_id": self.project.id,
            "assigned_to": self.assigned_to.id if self.assigned_to else None
        }