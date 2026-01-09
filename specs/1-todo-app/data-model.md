# Data Model: Todo In-Memory Python Console App

## Task Entity

The Task entity represents a single todo item in the application.

### Fields
- **id** (integer): Unique identifier for the task, automatically assigned when created
- **title** (string): The title of the task, required when creating a task
- **description** (string): Optional description of the task, can be empty
- **status** (string): The completion status of the task, either 'complete' or 'incomplete'

### Example
```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs, fruits",
    "status": "incomplete"
}
```

### Validation Rules
- ID must be a positive integer
- Title must not be empty or consist only of whitespace
- Status must be either 'complete' or 'incomplete'
- Description can be empty but must be a string if provided

### State Transitions
- A task can transition from 'incomplete' to 'complete' when marked as done
- A task can transition from 'complete' to 'incomplete' when unmarked
- A task's title and description can be updated while preserving its ID
- A task can be deleted, removing it entirely from the system

## Data Storage

Tasks are stored in memory using a Python list of dictionaries. Each dictionary represents a single task with the structure defined above.

### Example
```python
[
    {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, bread, eggs, fruits",
        "status": "incomplete"
    },
    {
        "id": 2,
        "title": "Walk the dog",
        "description": "",
        "status": "complete"
    }
]
```

### Operations
- **Create**: Add a new task dictionary to the list with a unique ID
- **Read**: Retrieve tasks from the list by ID or list all tasks
- **Update**: Modify the title, description, or status of a task in the list
- **Delete**: Remove a task dictionary from the list by ID
- **Mark**: Change the status field of a task in the list