class User:
    all_users = []
    id_counter = 1

    def __init__(self, name, email):
        self.id = User.id_counter
        self.name = name
        self.email = email
        self.projects = []
        User.id_counter += 1
        User.all_users.append(self)

    def add_project(self, project):
        self.projects.append(project)

    def get_projects(self):
        return self.projects

    @classmethod
    def find_by_id(cls, user_id):
        return next((u for u in cls.all_users if u.id == user_id), None)

    @classmethod
    def find_by_name(cls, name):
        return next((u for u in cls.all_users if u.name.lower() == name.lower()), None)

    def __repr__(self):
        return f"User({self.id}: {self.name}, {self.email})"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.id for p in self.projects]
        }