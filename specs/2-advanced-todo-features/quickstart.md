# Quickstart Guide: Advanced Todo Features

## Setting Up the Environment

1. Ensure you have Python 3.13+ installed on your system
2. Navigate to the project directory
3. The application runs without additional dependencies beyond Python's standard library

## Running the Application

To start the application, run the following command from the project root:

```bash
python src/cli/main.py
```

## Using Advanced Features

### Adding Tasks with Priority and Tags

To add a task with priority and tags:

```
> add
Title: Prepare quarterly report
Description: Financial report for Q4
Priority (high/medium/low): high
Tags (comma-separated): work,report,finance
Task added with ID: 1
```

### Searching Tasks

To search for tasks containing a specific keyword:

```
> search report
ID: 1 | Title: Prepare quarterly report | Description: Financial report for Q4 | Status: incomplete | Priority: high | Tags: work,report,finance
```

### Filtering Tasks

To filter tasks by priority:

```
> filter priority high
ID: 1 | Title: Prepare quarterly report | Description: Financial report for Q4 | Status: incomplete | Priority: high | Tags: work,report,finance
```

To filter tasks by status:

```
> filter status complete
ID: 2 | Title: Complete project | Description: Finish the project | Status: complete | Priority: medium | Tags: work,project
```

To filter tasks by tag:

```
> filter tag work
ID: 1 | Title: Prepare quarterly report | Description: Financial report for Q4 | Status: incomplete | Priority: high | Tags: work,report,finance
ID: 2 | Title: Complete project | Description: Finish the project | Status: complete | Priority: medium | Tags: work,project
```

### Sorting Tasks

To sort tasks by priority (high to low):

```
> sort priority
ID: 1 | Title: Prepare quarterly report | Description: Financial report for Q4 | Status: incomplete | Priority: high | Tags: work,report,finance
ID: 2 | Title: Complete project | Description: Finish the project | Status: complete | Priority: medium | Tags: work,project
ID: 3 | Title: Buy groceries | Description: Milk, bread, eggs | Status: incomplete | Priority: low | Tags: home
```

To sort tasks alphabetically:

```
> sort alphabetical
ID: 3 | Title: Buy groceries | Description: Milk, bread, eggs | Status: incomplete | Priority: low | Tags: home
ID: 2 | Title: Complete project | Description: Finish the project | Status: complete | Priority: medium | Tags: work,project
ID: 1 | Title: Prepare quarterly report | Description: Financial report for Q4 | Status: incomplete | Priority: high | Tags: work,report,finance
```

### Combining Operations

You can combine search, filter, and sort operations (syntax may vary based on implementation):

```
> search report filter priority high sort alphabetical
ID: 1 | Title: Prepare quarterly report | Description: Financial report for Q4 | Status: incomplete | Priority: high | Tags: work,report,finance
```

### Traditional Commands Still Work

All original functionality remains available:

- `list` - List all tasks
- `update <id>` - Update a task by ID
- `delete <id>` - Delete a task by ID
- `mark <id> <status>` - Mark a task as complete/incomplete
- `help` - Show available commands
- `quit` - Exit the application

## Error Handling

The application handles errors gracefully:

- If you enter an invalid command, you'll see an error message
- If you try to operate on a non-existent task ID, you'll see an error message
- If you enter invalid priority values, you'll see an error message
- If you enter invalid filter criteria, you'll see an error message