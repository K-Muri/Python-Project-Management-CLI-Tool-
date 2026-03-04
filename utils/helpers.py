import json
import os
from datetime import datetime
from models.user import User
from models.project import Project
from models.task import Task

DATA_FILE = "data/data.json"

def save_data():
    data = {
        "users": [u.to_dict() for u in User.all_users],
        "projects": [p.to_dict() for p in Project.all_projects],
        "tasks": [t.to_dict() for t in Task.all_tasks],
        "counters": {
            "user": User.id_counter,
            "project": Project.id_counter,
            "task": Task.id_counter
        }
    }
    
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def load_data():
    User.all_users = []
    User.id_counter = 1
    Project.all_projects = []
    Project.id_counter = 1
    Task.all_tasks = []
    Task.id_counter = 1
    
    if not os.path.exists(DATA_FILE):
        return
    
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        
        User.id_counter = data["counters"]["user"]
        Project.id_counter = data["counters"]["project"]
        Task.id_counter = data["counters"]["task"]
        
        users_dict = {}
        for u_data in data["users"]:
            user = User.__new__(User)
            user.id = u_data["id"]
            user.name = u_data["name"]
            user.email = u_data["email"]
            user.projects = []
            users_dict[user.id] = user
            User.all_users.append(user)
        
        projects_dict = {}
        for p_data in data["projects"]:
            project = Project.__new__(Project)
            project.id = p_data["id"]
            project.title = p_data["title"]
            project.description = p_data["description"]
            project.due_date = datetime.fromisoformat(p_data["due_date"])
            project.user = users_dict[p_data["user_id"]]
            project.tasks = []
            projects_dict[project.id] = project
            Project.all_projects.append(project)
            project.user.projects.append(project)
        
        for t_data in data["tasks"]:
            task = Task.__new__(Task)
            task.id = t_data["id"]
            task.title = t_data["title"]
            task.status = t_data["status"]
            task.project = projects_dict[t_data["project_id"]]
            task.assigned_to = users_dict[t_data["assigned_to"]] if t_data["assigned_to"] else None
            Task.all_tasks.append(task)
            task.project.tasks.append(task)
            
    except (json.JSONDecodeError, KeyError):
        User.all_users = []
        User.id_counter = 1
        Project.all_projects = []
        Project.id_counter = 1
        Task.all_tasks = []
        Task.id_counter = 1