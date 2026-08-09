## What is a JSON File
A JSON (JavaScript Object Notation) file is a lightweight, text-based format used to store and exchange data. Files containing JSON data carry the .json extension.

Although JSON originated from JavaScript, it is completely language-independent.

### Core Syntax & Rules
JSON stores data in two main structures: Key-Value Pairs (objects) and Ordered Lists (arrays).

### Key Syntax Rules
    Keys must be strings: Enclosed in double quotes ("key"). Single quotes ('key') cause a syntax error.

    Colons separate keys and values: "key": "value".

    Commas separate items: Separate multiple key-value pairs or array elements with a comma.

    No trailing commas: The last item in an object or array must not end with a comma.

    Braces vs. Brackets:

        {} Curly braces enclose an Object.

        [] Square brackets enclose an Array.

### Supported Data Types
JSON supports six basic data types:

| Data Type | Description | Example |
| :--- | :--- | :--- |
| **String** | Text wrapped in double quotes | `"status": "active"` |
| **Number** | Integer or floating-point number | `"age": 28`, `"price": 19.99` |
| **Boolean** | True or false values (lowercase) | `"is_verified": true` |
| **Null** | Empty or non-existent value | `"middle_name": null` |
| **Object** | Nested collection of key-value pairs | `"address": { "city": "Seattle" }` |
| **Array** | Ordered list of values | `"tags": ["python", "json", "api"]` |

### Practical Examples
#### 1. Basic Example (Simple Object)
Here is a simple JSON file representing a user profile:

```python
{
  "user_id": 101,
  "username": "alex_dev",
  "email": "alex@example.com",
  "is_active": true
}
```

#### 2. Complex Example (Nested Objects & Arrays)
In real-world applications (like REST APIs or configuration files), JSON data is often nested:

```python
{
  "company": "Tech Corp",
  "employee_count": 250,
  "departments": [
    {
      "name": "Engineering",
      "lead": "Sarah Connor",
      "projects": ["Cloud Migration", "API Redesign"]
    },
    {
      "name": "Design",
      "lead": "John Doe",
      "projects": ["UI Overhaul"]
    }
  ],
  "location": {
    "city": "San Francisco",
    "country": "USA"
  }
}
```
## Reading Input from a JSON File
Python uses json.load() to read a .json file and parse it directly into a native Python object (usually a dict or list).

Step 1: Create an Input JSON File (input.json)

```JSON
{
  "user_id": 101,
  "name": "Sarah Developer",
  "skills": ["Python", "Electrical Engineering", "Data Analysis"],
  "projects_completed": 4
}
```

Step 2: Read the JSON File in Python

```python
import json

# Open and read the JSON file
with open('input.json', 'r') as file:
    input_data = json.load(file)

# The data is now a standard Python dictionary
print(f"Loaded User: {input_data['name']}")
print(f"Skills: {', '.join(input_data['skills'])}")
```

## Producing Output in JSON Format
Python provides two primary methods to produce JSON output: 
json.dumps(): Converts a Python object into a JSON-formatted string (useful for printing or API responses).
json.dump(): Serializes a Python object directly into a .json file.

### Method A: Outputting as a JSON String (Console / API)
Use json.dumps() with the indent parameter to format the output with indentation (pretty-printing).

```python
import json

# Processed Python dictionary
result_data = {
    "status": "success",
    "code": 200,
    "user_summary": {
        "id": 101,
        "is_qualified": True, # Automatically converted to boolean true
        "total_skills": 3
    }
}

# Convert Python dict to a JSON string
json_output = json.dumps(result_data, indent=4)

print("--- JSON Output ---")
print(json_output)
```
Console Output:

```JSON
--- JSON Output ---
{
    "status": "success",
    "code": 200,
    "user_summary": {
        "id": 101,
        "is_qualified": true,
        "total_skills": 3
    }
}
```
### Method B: Saving JSON Output directly to a File 
Use json.dump() to write data into an output file.

```python
import json

output_data = {
    "job_id": "SDE1_PREP",
    "status": "completed",
    "results": [10, 20, 30, 40]
}

# Write output to output.json
with open('output.json', 'w') as file:
    json.dump(output_data, file, indent=4)

print("Data successfully written to output.json")
```

### Complete End-to-End Example (Input → Process → Output)
Here is a script that takes input from a JSON file, processes it, and writes the output back to a new JSON file.

```python
import json

# 1. Read input from input.json
with open('input.json', 'r') as infile:
    data = json.load(infile)

# 2. Process/modify the data in Python
data['projects_completed'] += 1
data['skills'].append('JSON Parsing')
data['status'] = 'Active'

# 3. Write updated output to output.json
with open('output.json', 'w') as outfile:
    json.dump(data, outfile, indent=4)

print("Processing complete. Updated data saved to output.json.")
```
### Python to JSON Type Mapping Reference
When Python converts objects to JSON, it automatically translates types:
| Python Type | JSON Equivalent |
| :--- | :--- |
| `dict` | Object (`{}`) |
| `list`, `tuple` | Array (`[]`) |
| `str` | String (`""`) |
| `int`, `float` | Number |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

## Location of .json file
- Where the .json file is created in the directory is important.
- The code will run in a particular directory and try to fetch the .json file.
- If the .json file is in some other directory, then errors will arise.
- To prevent this the following piece of code is used to create .json files in the exact same directory as the python file.

```python
from pathlib import Path
    # Needed for strong path files

DB_FILE = "tasks.json"
    # Data Base file name

script_dir = Path(__file__).resolve().parent
    # Get the directory where this Python script is stored
DBF_path = script_dir / DB_FILE
    # Full directory address for this database file
```