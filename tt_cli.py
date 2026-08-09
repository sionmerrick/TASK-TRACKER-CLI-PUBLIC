#import os; os.system('cls') #Clear the terminal
import json
    # for handling .json files
from pathlib import Path
    # Needed for strong path files
import argparse
    # argparse is an inbuilt module of python for providing CLI
    # CLI: Command Line Interface
    # i.e converts strings entered into terminal as commands
    # Created in a 3 Step Process
from datetime import datetime, timezone
    # For creating timestamps

DB_FILE = "tasks.json"
    # Data Base file name

script_dir = Path(__file__).resolve().parent
    # Get the directory where this Python script is stored
DBF_path = script_dir / DB_FILE
    # Full directory address for the database file
    # This will make sure our data base file is created
    # in the same directory where our python file is present.

def load_tasks():
    # 1. Check if the file exists
    if not DBF_path.exists():
        print(f"File not found. Creating a new one at: {DBF_path}")
        
        # Initial empty list to store tasks
        initial_data = []
        
        # Create and write initial data to the file
        with open(DBF_path, "w") as file:
            json.dump(initial_data, file, indent=4)
            
        return initial_data

    # 2. If present, read data from it
    else:
        print(f"Loading existing tasks from: {DBF_path}")
        with open(DBF_path, "r") as file:
            try:
                tasks = json.load(file)
                return tasks
            except json.JSONDecodeError:
                # Fallback if the file exists but was manually wiped/corrupted
                print("Warning: File was corrupted or empty. Returning empty list.")
                return []

def add_task(description):
    now = datetime.now(timezone.utc).isoformat()
    task = {
        "id": max([task["id"] for task in tasks_data], default=0)+1,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }

    # Add the new tasks_data list into the DB File
    tasks_data.append(task)
    with open(DBF_path, "w") as file:
        json.dump(tasks_data, file, indent=4)

    print(f"The task ID is: {task["id"]}")

def delete_task(id):
    for task in tasks_data:
        if task["id"] == id:
            del_task = task

    # Add the tasks_data list into the DB File after deleting the required task
    tasks_data.remove(del_task)
    with open(DBF_path, "w") as file:
        json.dump(tasks_data, file, indent=4)

def delete_all():
    tasks_data = []

    # Add empty list into data base to delete all tasks
    with open(DBF_path, "w") as file:
        json.dump(tasks_data, file, indent=4)

def update_task(id, description):
    now = datetime.now(timezone.utc).isoformat()
    for task in tasks_data:
        if task["id"] == id:
            task["description"] = description
            task["updatedAt"] = now
    
    # Add the updated tasks_data list into the DB File.
    with open(DBF_path, "w") as file:
        json.dump(tasks_data, file, indent=4)

def chng_status(id, status):
    now = datetime.now(timezone.utc).isoformat()
    for task in tasks_data:
        if task["id"] == id:
            task["status"] = status
            task["updatedAt"] = now

    # Add the changed status tasks_data list into the DB File.
        with open(DBF_path, "w") as file:
            json.dump(tasks_data, file, indent=4)

def list_tasks(attr):
    match attr:
        case "todo":
            for task in tasks_data:
                if task["status"] == "todo":
                    print_legibly(task)
        case "in_progress":
            for task in tasks_data:
                if task["status"] == "in_progress":
                    print_legibly(task)
        case "done":
            for task in tasks_data:
                if task["status"] == "done":
                    print_legibly(task)
        case _:
            for task in tasks_data:
                print_legibly(task)

def print_legibly(task):
    print() #provides one single line gap
    for key in task:
        print(f"{key}: {task[key]}")    

def main():
    #----WORK OF THIS FUNCTION----
    # Using argparse library of python the Command Line Interface is made.
    # Using library is not allowed, but I was not able to do it without it.
    # Yes, I have used help from Chatgpt extensively.
    #-----------------------------
    
    # 1. Create the main reader/ parser
    parser = argparse.ArgumentParser(description = "Task Tracker CLI")
        # ArgumentParser takes input and breaks into smaller chunks.
        # to avoid writing argparse.ArgumentParser() many times,
        # it is stored in parser variable.

    # 2. Create the subcommand manager
    # 'dest="command"' saves the action name ('add' or 'delete') into args.command
    subparsers = parser.add_subparsers(dest = "command", required = True)
        # parser.add_subparsers is stored in variable subparsers

    # --- Subcommand: add ---
    # Handles: adds a task to the database
    parser_add = subparsers.add_parser("add", help="Add a new task")
    parser_add.add_argument("task", type=str, help="Describe your task")

    # --- Subcommand: delete ---
    # Handles: deletes task with ID from the database
    parser_delete = subparsers.add_parser("delete", help="Delete an existing task")
    parser_delete.add_argument("ID", type=int, help="Delete task with this ID")

    # --- Subcommand: delete_all ---
    # Handles: delete all tasks from the database
    parser_delete = subparsers.add_parser("delete_all", help="Delete all existing task")

    # --- Subcommand: update ---
    # Handles: Updates task with ID with new description 
    parser_update = subparsers.add_parser("update", help="Update task attributes")
    parser_update.add_argument("ID", type=int, help="Update task attributes with this ID")
    parser_update.add_argument("task", type=str, help="New name or description for the task")

    # --- Subcommand: status ---
    # Handles: changes status of task with ID
    parser_md = subparsers.add_parser("status", help="change status of task")
    parser_md.add_argument("ID", type=int, help="Update status of task with ID")
    parser_md.add_argument("--in_progress", action="store_true", help="Update status of task with ID to in_progress")
    parser_md.add_argument("--done", action="store_true", help="Update status of task with ID to done")

    # --- Subcommand: list ---
    # Handles: prints all tasks irrespective of status
    parser_list = subparsers.add_parser("list", help="list all tasks")
    parser_list.add_argument("--todo", action="store_true", help="list all tasks with status todo")
    parser_list.add_argument("--in_progress", action="store_true", help="list all tasks with status in-progress")
    parser_list.add_argument("--done", action="store_true", help="list all tasks with status done")

    # 3. Parse terminal arguments
    args = parser.parse_args()

    # 4. Check args.command to see which action was chosen
    match args.command:
        case "add":
            print(f"✅ Added '{args.task}' to the database!")
            add_task(args.task)
        case "delete":
            print(f"❌ Deleted '{args.ID}' from the database!")
            delete_task(args.ID)
        case "delete_all":
            print("⚠️ All tasks deleted from Database ⚠️")
            delete_all()
        case "update":
            print(f"Updated '{args.ID}' from the database with '{args.task}'!")
            update_task(args.ID, args.task)
            # case "mark-in-progress" | "mark-done":
            #     status = "in_progress" if args.command == "mark-in-progress" else "done"
            #     print(f"Task '{args.ID}' marked as {status}")
            #     chng_status(args.ID, status)
        case "status":
            #Match based on which boolean flag is set to True
            match (args.in_progress, args.done):
                case (True, _):
                    print(f"Task '{args.ID}' marked as in_progress")
                    chng_status(args.ID, "in_progress")
                case (_, True):
                    print(f"Task '{args.ID}' marked as done")
                    chng_status(args.ID, "done")
        case "list":
            # Match based on which boolean flag is set to True
            match (args.todo, args.in_progress, args.done):
                case (True, _, _):
                    print("📋 Listing all 'TODO' tasks...")
                    # Call function: list_tasks(status="todo")
                    list_tasks("todo")

                case (_, True, _):
                    print("⏳ Listing all 'IN PROGRESS' tasks...")
                    # Call function: list_tasks(status="in-progress")
                    list_tasks("in_progress")

                case (_, _, True):
                    print("✅ Listing all 'DONE' tasks...")
                    # Call function: list_tasks(status="done")
                    list_tasks("done")

                case _:
                    print("📄 Listing ALL tasks...")
                    # Call function: list_tasks(status="all")
                    list_tasks(" ")
        case _:
            parser.print_help()

if __name__ == "__main__":
    #load tasks from Data Base JSON file to tasks_data list.
    tasks_data = load_tasks()
    #Call main function
    main()