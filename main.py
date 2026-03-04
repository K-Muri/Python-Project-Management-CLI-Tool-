import argparse
from datetime import datetime
from rich.console import Console
from rich.table import Table
from dateutil import parser

from models.user import User
from models.project import Project
from models.task import Task
from utils.helpers import save_data, load_data

console = Console()

def add_user(args):
    user = User(args.name, args.email)
    save_data()
    console.print(f"[green]ADDED[/green] User: {user.name} (ID: {user.id})")

def list_users(args):
    if not User.all_users:
        console.print("[yellow]No users found.[/yellow]")
        return
    
    table = Table(title="Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email")
    table.add_column("Projects", justify="right")
    
    for user in User.all_users:
        table.add_row(
            str(user.id),
            user.name,
            user.email,
            str(len(user.projects))
        )
    
    console.print(table)

def add_project(args):
    user = User.find_by_name(args.user)
    if not user:
        console.print(f"[red]ERROR[/red] User '{args.user}' not found.")
        return
    
    try:
        due_date = parser.parse(args.due_date)
    except:
        console.print("[red]ERROR[/red] Invalid date format. Use YYYY-MM-DD")
        return
    
    project = Project(args.title, args.description, due_date, user)
    save_data()
    console.print(f"[green]ADDED[/green] Project '{project.title}' to {user.name}")

def list_projects(args):
    if not Project.all_projects:
        console.print("[yellow]No projects found.[/yellow]")
        return
    
    table = Table(title="Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Title")
    table.add_column("User")
    table.add_column("Due Date")
    table.add_column("Tasks", justify="right")
    
    for project in Project.all_projects:
        table.add_row(
            str(project.id),
            project.title,
            project.user.name,
            project.due_date.strftime("%Y-%m-%d"),
            str(len(project.tasks))
        )
    
    console.print(table)

def add_task(args):
    project = next((p for p in Project.all_projects if p.title.lower() == args.project.lower()), None)
    if not project:
        console.print(f"[red]ERROR[/red] Project '{args.project}' not found.")
        return
    
    assigned_user = None
    if args.assign:
        assigned_user = User.find_by_name(args.assign)
        if not assigned_user:
            console.print(f"[red]ERROR[/red] User '{args.assign}' not found.")
            return
    
    task = Task(args.title, project, assigned_user)
    save_data()
    console.print(f"[green]ADDED[/green] Task '{task.title}' to project '{project.title}'")

def list_tasks(args):
    if not Task.all_tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return
    
    table = Table(title="Tasks")
    table.add_column("ID", style="cyan")
    table.add_column("Title")
    table.add_column("Status")
    table.add_column("Project")
    table.add_column("Assigned To")
    
    for task in Task.all_tasks:
        table.add_row(
            str(task.id),
            task.title,
            "Complete" if task.status == "complete" else "Pending",
            task.project.title,
            task.assigned_to.name if task.assigned_to else "Unassigned"
        )
    
    console.print(table)

def complete_task(args):
    task = next((t for t in Task.all_tasks if t.id == args.task_id), None)
    if not task:
        console.print(f"[red]ERROR[/red] Task ID {args.task_id} not found.")
        return
    
    task.mark_complete()
    save_data()
    console.print(f"[green]COMPLETED[/green] Task '{task.title}'")

def user_projects(args):
    user = User.find_by_name(args.user)
    if not user:
        console.print(f"[red]ERROR[/red] User '{args.user}' not found.")
        return
    
    if not user.projects:
        console.print(f"[yellow]NOTICE[/yellow] {user.name} has no projects.")
        return
    
    table = Table(title=f"{user.name}'s Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Project")
    table.add_column("Due Date")
    table.add_column("Tasks", justify="right")
    
    for project in user.projects:
        table.add_row(
            str(project.id),
            project.title,
            project.due_date.strftime("%Y-%m-%d"),
            str(len(project.tasks))
        )
    
    console.print(table)

def main():
    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool",
        epilog="Use %(prog)s {command} --help for command-specific help"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    parser_user = subparsers.add_parser("add-user", help="Add a new user")
    parser_user.add_argument("--name", required=True, help="User's full name")
    parser_user.add_argument("--email", required=True, help="User's email address")
    parser_user.set_defaults(func=add_user)
    
    parser_list = subparsers.add_parser("list-users", help="List all users")
    parser_list.set_defaults(func=list_users)
    
    parser_project = subparsers.add_parser("add-project", help="Add a new project")
    parser_project.add_argument("--user", required=True, help="User name to assign project to")
    parser_project.add_argument("--title", required=True, help="Project title")
    parser_project.add_argument("--description", default="", help="Project description")
    parser_project.add_argument("--due-date", required=True, help="Due date (YYYY-MM-DD)")
    parser_project.set_defaults(func=add_project)
    
    parser_list_proj = subparsers.add_parser("list-projects", help="List all projects")
    parser_list_proj.set_defaults(func=list_projects)
    
    parser_task = subparsers.add_parser("add-task", help="Add a new task")
    parser_task.add_argument("--project", required=True, help="Project title")
    parser_task.add_argument("--title", required=True, help="Task title")
    parser_task.add_argument("--assign", help="Assign to user name")
    parser_task.set_defaults(func=add_task)
    
    parser_list_tasks = subparsers.add_parser("list-tasks", help="List all tasks")
    parser_list_tasks.set_defaults(func=list_tasks)
    
    parser_complete = subparsers.add_parser("complete-task", help="Mark a task as complete")
    parser_complete.add_argument("task_id", type=int, help="ID of task to complete")
    parser_complete.set_defaults(func=complete_task)
    
    parser_user_proj = subparsers.add_parser("user-projects", help="List projects for a user")
    parser_user_proj.add_argument("--user", required=True, help="User name")
    parser_user_proj.set_defaults(func=user_projects)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    args.func(args)

if __name__ == "__main__":
    load_data()
    main()