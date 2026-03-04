# Project Management CLI Tool

A command-line interface application for managing users, projects, and tasks. Built with Python, this tool allows you to track multiple users, their projects, and associated tasks with full data persistence.

## Features

- **User Management**: Create and list users
- **Project Management**: Add projects to users with due dates
- **Task Management**: Create tasks, assign to users, mark as complete
- **Data Persistence**: All data saved to JSON file
- **Beautiful CLI**: Rich formatting with tables and colors

## Installation

pip install -r requirements.txt

# Add a new user
python main.py add-user --name "John Doe" --email "john@example.com"

# List all users
python main.py list-users

# Add a project to a user
python main.py add-project --user "John Doe" --title "New Project" --description "Optional description" --due-date "2025-12-31"

# List all projects
python main.py list-projects

# List projects for a specific user
python main.py user-projects --user "John Doe"

# Add a task to a project
python main.py add-task --project "New Project" --title "Task name" --assign "John Doe"

# List all tasks
python main.py list-tasks

# Mark a task as complete
python main.py complete-task 1

Dependencies are in the requirements.txt