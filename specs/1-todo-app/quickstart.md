# Quickstart Guide: Todo In-Memory Python Console App

## Getting Started

The Todo In-Memory Python Console App is a simple command-line application that allows you to manage your tasks. The application stores tasks in memory only, so all data will be lost when the application exits.

## Running the Application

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
New Title: Buy groceries and cook dinner
New Description: Milk, bread, eggs, fruits, and ingredients for dinner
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