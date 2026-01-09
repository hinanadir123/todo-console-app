# Data Model: Advanced Todo Features

## Task Entity

The Task entity will be extended from the base implementation to include priority and tags functionality:

### Fields
- **id** (int): Unique identifier for the task
- **title** (str): The title of the task
- **description** (str): Optional description of the task
- **status** (str): The completion status of the task ('complete' or 'incomplete')
- **priority** (str): The priority level of the task ('high', 'medium', 'low')
- **tags** (list of str): List of tags/categories associated with the task

### Relationships
- No direct relationships with other entities (remains a standalone entity)

### Validation Rules
- **id**: Must be a positive integer, unique across all tasks
- **title**: Cannot be empty or None
- **status**: Must be either 'complete' or 'incomplete'
- **priority**: Must be one of 'high', 'medium', or 'low'
- **tags**: Must be a list of strings, individual tags should not be empty

### State Transitions
- **status**: Can transition between 'complete' and 'incomplete' states
- **priority**: Can be updated to any valid priority value
- **tags**: Can be added, removed, or replaced

## TaskList/Collection Entity

### Fields
- **tasks** (list of Task): Collection of all tasks
- **next_id** (int): Counter for generating unique IDs

### Operations
- **add_task**: Creates a new task with the next available ID
- **get_all_tasks**: Retrieves all tasks
- **get_task_by_id**: Retrieves a specific task by ID
- **update_task**: Modifies task properties
- **delete_task**: Removes a task
- **mark_task**: Updates task status
- **search_tasks**: Finds tasks by keyword in title or description
- **filter_tasks**: Filters tasks by priority, status, or tags
- **sort_tasks**: Orders tasks by priority, alphabetically, etc.