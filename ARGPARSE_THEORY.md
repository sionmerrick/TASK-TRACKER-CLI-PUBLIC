# argparse python library

at start of program write:
```python
import argparse
```
Think of argparse as a smart input reader for your terminal scripts.

When you run a Python script in your terminal, argparse reads whatever extra text you type after python script.py and turns it into neat Python variables.

Let's break it down in 3 simple steps, starting from scratch without any database or subcommands.

## 1. The Core Idea: Reading 3 Parts

Every argparse program follows the exact same 3 steps:

```python
import argparse

# Step 1: Create the reader
parser = argparse.ArgumentParser()

# Step 2: Tell it what words to expect
parser.add_argument("name")

# Step 3: Read what the user typed in the terminal
args = parser.parse_args()

print(f"Hello, {args.name}!")
```
### How to run this in terminal:
Save this code as greet.py and run it:

```bash
$ python greet.py Rahul
Hello, Rahul!
```
    Key Rule: If you write "name" without dashes, it becomes a required argument. If you run python greet.py without typing a name, Python will automatically stop you and print an error!

## 2. Adding Optional Flags (-- dashes)
What if you want to give the user an optional setting? Just add dashes -- in front of the argument name!

```python
import argparse

parser = argparse.ArgumentParser()

# Required positional argument
parser.add_argument("name")

# Optional argument (defaults to 1 if not provided)
parser.add_argument("--count", type=int, default=1)

args = parser.parse_args()

# Print the name as many times as requested
for _ in range(args.count):
    print(f"Hello, {args.name}!")
```

### How to run this in terminal:
- Without the optional flag:
```bash
$ python greet.py Priya
Hello, Priya!
```
- With the optional flag:
```bash
$ python greet.py Priya --count 3
Hello, Priya!
Hello, Priya!
Hello, Priya!
```
    Notice: type=int automatically converts --count 3 into the number 3 instead of the text "3".

## 3. On/Off Switches (action="store_true")
Sometimes you don't want to pass a value (like a name or number)—you just want a True/False switch.

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument("name")

# If --uppercase is typed in terminal, args.uppercase becomes True. Otherwise, False.
parser.add_argument("--uppercase", action="store_true")

args = parser.parse_args()

if args.uppercase:
    print(f"HELLO, {args.name.upper()}!")
else:
    print(f"Hello, {args.name}!")
```

### How to run this in terminal:
- Default (flag absent):

```Bash
$ python greet.py Amit
Hello, Amit!
```
- With switch turned ON:

```Bash
$ python greet.py Amit --uppercase
HELLO, AMIT!
```
## 4. Bonus: Free --help Menu!
Without writing any extra code, argparse creates a help guide for your script automatically! Just type --help:

```Bash
$ python greet.py --help
usage: greet.py [-h] [--uppercase] name

positional arguments:
  name

options:
  -h, --help   show this help message and exit
  --uppercase
```
## 5. Quick Cheat Sheet

| Code | Type | Requirement | What it does |
| :--- | :--- | :--- | :--- |
| `add_argument("name")` | Positional | Required | Takes the next word typed in terminal. |
| `add_argument("--age", type=int)` | Flag | Optional | Expects a number after `--age`. |
| `add_argument("-v", "--verbose")` | Flag | Optional | Accepts short (`-v`) or long (`--verbose`) version. |
| `add_argument("--shout", action="store_true")` | Switch | Optional | Returns `True` if typed, `False` if omitted. |

## 6. Sub-Commands

```python
def main():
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

    # --- Subcommand: update ---
    # Handles: Updates task with ID with new description 
    parser_update = subparsers.add_parser("update", help="Update task attributes")
    parser_update.add_argument("ID", type=int, help="Update task attributes with this ID")
    parser_update.add_argument("task", type=str, help="New name or description for the task")

    # --- Subcommand: mark-in-progress ---
    # Handles: changes status of task with ID to in-progress
    parser_mip = subparsers.add_parser("mark-in-progress", help="change status of task to in-progress")
    parser_mip.add_argument("ID", type=int, help="Update task with ID status to in-progress ")

    # --- Subcommand: mark-done ---
    # Handles: changes status of task with ID to done
    parser_md = subparsers.add_parser("mark-done", help="change status of task to done")
    parser_md.add_argument("ID", type=int, help="Update task with ID status to done")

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
        case "delete":
            print(f"❌ Deleted '{args.ID}' from the database!")
        case "update":
            print(f"Updated '{args.ID}' from the database with '{args.task}'!")
        case "mark-in-progress" | "mark-done":
            status = "in-progress" if args.command == "mark-in-progress" else "done"
            print(f"Task '{args.ID}' marked as {status}")
        case "list":
            # Match based on which boolean flag is set to True
            match (args.todo, args.in_progress, args.done):
                case (True, _, _):
                    print("📋 Listing all 'TODO' tasks...")
                    # Call function: list_tasks(status="todo")

                case (_, True, _):
                    print("⏳ Listing all 'IN PROGRESS' tasks...")
                    # Call function: list_tasks(status="in-progress")

                case (_, _, True):
                    print("✅ Listing all 'DONE' tasks...")
                    # Call function: list_tasks(status="done")

                case _:
                    print("📄 Listing ALL tasks...")
                    # Call function: list_tasks(status="all")
        case _:
            parser.print_help()

if __name__ == "__main__":
    main()
```