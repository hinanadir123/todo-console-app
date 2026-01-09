# API Contracts: Todo In-Memory Python Console App

## Command Interface Specification

This document specifies the command-line interface for the Todo In-Memory Python Console App.

### Command Format
The application accepts text-based commands through the console interface.

### Available Commands

#### 1. Add Task
- **Command**: `add`
- **Input**: 
  - Title (required, string)
  - Description (optional, string)
- **Output**: 
  - Success: "Task added with ID: {id}"
  - Error: Error message
- **Behavior**: Creates a new task with a unique ID and 'incomplete' status

#### 2. List Tasks
- **Command**: `list`
- **Input**: None
- **Output**: 
  - Success: List of all tasks in format "ID: {id} | Title: {title} | Description: {description} | Status: {status}"
  - Error: Error message
- **Behavior**: Displays all tasks with their details

#### 3. Update Task
- **Command**: `update {id}`
- **Input**: 
  - ID (required, integer)
  - New Title (required, string)
  - New Description (optional, string)
- **Output**: 
  - Success: "Task updated successfully"
  - Error: Error message
- **Behavior**: Updates the title and description of the specified task

#### 4. Delete Task
- **Command**: `delete {id}`
- **Input**: 
  - ID (required, integer)
- **Output**: 
  - Success: "Task deleted successfully"
  - Error: Error message
- **Behavior**: Removes the specified task from the list

#### 5. Mark Task
- **Command**: `mark {id} {status}`
- **Input**: 
  - ID (required, integer)
  - Status (required, string: 'complete' or 'incomplete')
- **Output**: 
  - Success: "Task marked as {status}"
  - Error: Error message
- **Behavior**: Changes the status of the specified task

#### 6. Quit Application
- **Command**: `quit`
- **Input**: None
- **Output**: "Goodbye!"
- **Behavior**: Exits the application cleanly

### Error Handling
- Invalid commands: "Error: Unknown command '{command}'. Available commands: add, list, update, delete, mark, quit"
- Invalid IDs: "Error: Task with ID {id} does not exist"
- Invalid status: "Error: Status must be 'complete' or 'incomplete'"
- Empty titles: "Error: Task title cannot be empty"