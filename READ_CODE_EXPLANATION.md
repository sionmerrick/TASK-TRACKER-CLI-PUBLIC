# TASK TRACKER CLI PROJECT

## REQUIREMENTS

#### 1. A Command Line Interface (CLI) for interfacing with the tasks
``` bash
<File Directory where your code file is> python <code file name> <command> <sub-commands> <input data>
```
``` bash
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py status --in_progress 4

PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py add "Buy Groceries"
```

#### 2. Task Attributes
Each task should have the following properties:

    id: A unique identifier for the task

    description: A short description of the task

    status: The status of the task (todo, in-progress, done)

    createdAt: The date and time when the task was created

    updatedAt: The date and time when the task was last updated

#### 3. Data Base should be a .json file
For this code **tasks.json** is the data base file

## CODE EXPLANATION

#### Following imports are used
```python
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
```

#### Crete Data Base file in the same directory as the code file
```python
DB_FILE = "tasks.json"
    # Data Base file name

script_dir = Path(__file__).resolve().parent
    # Get the directory where this Python script is stored
DBF_path = script_dir / DB_FILE
    # Full directory address for the database file
    # This will make sure our data base file is created
    # in the same directory where our python file is present.
```

#### Different functions used

```python
def load_tasks(): #load all tasks from data base to a local variable
def add_task(description): #add tasks to data base
def delete_task(id): #delete task with the given ID from data base
def delete_all(): #delete all tasks from data base
def update_task(id, description): #update task with given id with the given description
def chng_status(id, status): #change status of task
def list_tasks(attr): #list tasks (inside it logic for choosing what to print is present)
def print_legibly(task): #prints the tasks legibly
def main(): #contains code for CLI using argparse library of python
```

#### Tasks are in form of dictionary (logic inside def add_tasks( ):)
```python
now = datetime.now(timezone.utc).isoformat() #stores current time in now
    task = {
        "id": max([task["id"] for task in tasks_data], default=0)+1,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }
```

#### Different CLI commands (Logic written in def main( ):)
```bash
positional arguments:
  {add,delete,delete_all,update,status,list}
    add                 Add a new task
    delete              Delete an existing task
    delete_all          Delete all existing
                        task
    update              Update task attributes
    status              change status of task
    list                list all tasks

options:
  -h, --help            show this help message
                        and exit
```
#### The above commands are given like this
``` bash
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py status --in_progress 4

PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py add "Buy Groceries"
```

#### How to write tasks into the data base file (.json file)
```python
DB_FILE = "tasks.json"
    # Data Base file name
script_dir = Path(__file__).resolve().parent
    # Get the directory where this Python script is stored
DBF_path = script_dir / DB_FILE
    # Full directory address for the database file
    # This will make sure our data base file is created
    # in the same directory where our python file is present.

# Add tasks_data list into the DB File
with open(DBF_path, "w") as file:
    json.dump(tasks_data, file, indent=4)
```

#### How to read tasks from the data base file (.json file)
```python
with open(DBF_path, "r") as file:
    tasks = json.load(file)
```