# Todo In-Memory Python Console App

A simple command-line todo application that stores tasks in memory with no file or database persistence. Users interact via console inputs to add, list, update, delete, and mark tasks as complete/incomplete.

## Features

- Add new tasks with title and description
- List all tasks with their ID, title, description, and status
- Update task details by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID
- In-memory storage (data is lost when application exits)

## Requirements

- Python 3.13+

## Getting Started

1. Make sure you have Python 3.13+ installed on your system
2. Navigate to the project directory
3. Run the application with the following command:

```bash
python src/cli/main.py
```

## Available Commands

Once the application is running, you can use the following commands:

- `add` - Add a new task
- `list` - List all tasks
- `update <id>` - Update a task by ID
- `delete <id>` - Delete a task by ID
- `mark <id> <status>` - Mark a task as complete/incomplete
- `help` - Show available commands
- `quit` - Exit the application

### Adding a Task
```
> add
Title: Buy groceries
Description: Milk, bread, eggs, fruits
Task added with ID: 1
```

### Listing Tasks
```
> list
ID: 1 | Title: Buy groceries | Description: Milk, bread, eggs, fruits | Status: incomplete
ID: 2 | Title: Walk the dog | Description: | Status: complete
```

### Updating a Task
```
> update 1
New Title (current: Buy groceries): Buy groceries and cook dinner
New Description (current: Milk, bread, eggs, fruits): Milk, bread, eggs, fruits, and ingredients for dinner
Task updated successfully
```

### Deleting a Task
```
> delete 2
Task deleted successfully
```

### Marking a Task
```
> mark 1 complete
Task marked as complete
```

### Exiting the Application
```
> quit
Goodbye!
```

## Error Handling

The application handles errors gracefully:

- If you enter an invalid command, you'll see an error message
- If you try to operate on a non-existent task ID, you'll see an error message
- If you enter invalid status values, you'll see an error message

## Architecture

The application follows a clean architecture with separation of concerns:

- `src/models/task.py`: Contains the Task entity
- `src/services/todo_service.py`: Contains business logic for todo operations
- `src/cli/main.py`: Contains the command-line interface and main application loop
- `src/lib/utils.py`: Contains utility functions
- `tests/unit/`: Contains unit tests
- `tests/integration/`: Contains integration tests