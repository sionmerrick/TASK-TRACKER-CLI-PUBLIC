# HOW TO RUN TASK TARCKER CLI CODE & CHECK

## GitHub Link for this project Repository
    https://github.com/sionmerrick/TASK-TRACKER-CLI-PUBLIC

## Roadmap Project url (Project Name: task tracker)
    https://roadmap.sh/projects/task-tracker

## FILE IDENTIFICATION
    tt_cli.py: this is the code file (written in python)
    tasks.json: is the data base file (JSON file)

> NOTE: You can only download the **tt_cli.py** file and run, this will create a **tasks.json** file in the same directory.

## HOW TO GIVE COMMANDS
### Following commands are available
```bash
positional arguments:
  {add,delete,delete_all,update,status,list}
    add                 Add a new task             - Give a string along with it
    delete              Delete an existing task    - Give task ID
    delete_all          Delete all existing        - No attachment required
                        task
    update              Update task attributes     - Give task ID and a string
    status              change status of task      - Give ID & --in_progress or --done
    list                list all tasks             - --todo, --in_progress, --done or blank

options:
  -h, --help            show this help message
                        and exit
```
### The above commands are given like this
``` bash
#---- COMMANDS: add, update, status, delete, delete_all ----
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py add "Buy Groceries"
# adds "Buy Groceries" to the data base and returns task ID 1
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py update 1 "Buy Groceries & Meat"
# Updates task 1 description to "Buy Groceries & Meat"
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py status 1 --in_progress
# Changes the task 1 status from todo to in_progress
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py add "Learn Driving"
# adds "Learn Driving" to the data base and returns task ID 2
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py status 2 --done
# Changes the task 1 status from todo to done
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py delete 2
# Deletes task 2 from data base
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py delete_all
# Deletes all tasks from data base

#---- COMMANDS: list, list --todo, list --in_progress, list --done ----
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py add "Make a Rocket"
# returns task ID 1
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py add "Travel to Mars"
# returns task ID 2
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py add "Start New Civilization"
# returns task ID 3
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py status 1 --done
# task 1 status is now done
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py status 2 --in_progress
# task 1 status is now done
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py list
# prints all tasks
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py list --todo
# prints all tasks with status as todo
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py list --in_progress
# prints all tasks with status as in_progress
PS D:\Drive_F\Repository_1\TASK-TRACKER-CLI> python tt_cli.py list --done
# prints all tasks with status as done
```
### After the above instructions in terminal, the data base file will hold data like this:

```json
[
    {
        "id": 1,
        "description": "Make a Rocket",
        "status": "done",
        "createdAt": "2026-08-09T09:02:30.477223+00:00",
        "updatedAt": "2026-08-09T09:03:24.946512+00:00"
    },
    {
        "id": 2,
        "description": "Travel to Mars",
        "status": "in_progress",
        "createdAt": "2026-08-09T09:02:53.001213+00:00",
        "updatedAt": "2026-08-09T09:03:41.268840+00:00"
    },
    {
        "id": 3,
        "description": "Start New Civilization",
        "status": "todo",
        "createdAt": "2026-08-09T09:03:07.768364+00:00",
        "updatedAt": "2026-08-09T09:03:07.768364+00:00"
    }
]
```