"""
Main CLI application for the Todo In-Memory Python Console App.
"""
import sys
from src.services.todo_service import TodoService
from src.lib.utils import validate_task_title, validate_task_priority, validate_task_tags


def main():
    """
    Main entry point for the Todo CLI application.
    """
    print("Welcome to the Todo In-Memory Python Console App!")
    print("Type 'help' for available commands or 'quit' to exit.")

    todo_service = TodoService()

    while True:
        try:
            command = input("\n> ").strip().lower()

            if command == "quit":
                print("Goodbye!")
                break
            elif command == "help":
                show_help()
            elif command == "add":
                handle_add_command(todo_service)
            elif command == "list":
                handle_list_command(todo_service)
            elif command.startswith("update"):
                handle_update_command(todo_service, command)
            elif command.startswith("delete"):
                handle_delete_command(todo_service, command)
            elif command.startswith("mark"):
                handle_mark_command(todo_service, command)
            elif command.startswith("search"):
                handle_search_command(todo_service, command)
            elif command.startswith("filter"):
                handle_filter_command(todo_service, command)
            elif command.startswith("sort"):
                handle_sort_command(todo_service, command)
            else:
                print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


def show_help():
    """
    Display help information with available commands.
    """
    print("\nAvailable commands:")
    print("  add          - Add a new task")
    print("  list         - List all tasks")
    print("  update <id>  - Update a task by ID")
    print("  delete <id>  - Delete a task by ID")
    print("  mark <id> <status> - Mark a task as complete/incomplete")
    print("  search <keyword> - Search tasks by keyword")
    print("  filter <criteria> <value> - Filter tasks by criteria (status, priority, tag)")
    print("  sort <method> - Sort tasks by method (priority, alphabetical)")
    print("  help         - Show this help message")
    print("  quit         - Exit the application")


def handle_add_command(todo_service):
    """
    Handle the 'add' command to add a new task.

    Args:
        todo_service (TodoService): The todo service instance
    """
    try:
        title = input("Title: ").strip()

        if not validate_task_title(title):
            print("Error: Task title cannot be empty")
            return

        description = input("Description: ").strip()

        # Get priority input
        priority_input = input("Priority (high/medium/low, default: medium): ").strip().lower()
        if not priority_input:
            priority_input = "medium"
        elif not validate_task_priority(priority_input):
            print("Error: Priority must be 'high', 'medium', or 'low'")
            return

        # Get tags input
        tags_input = input("Tags (comma-separated, optional): ").strip()
        tags = []
        if tags_input:
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
            if not validate_task_tags(tags):
                print("Error: Tags must be non-empty strings")
                return

        task = todo_service.add_task(title, description, priority=priority_input, tags=tags)
        print(f"Task added with ID: {task.id}")

    except KeyboardInterrupt:
        print("\nAdd operation cancelled.")
    except EOFError:
        print("\nAdd operation cancelled.")


def handle_list_command(todo_service):
    """
    Handle the 'list' command to list all tasks.

    Args:
        todo_service (TodoService): The todo service instance
    """
    tasks = todo_service.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(f"ID: {task.id} | Title: {task.title} | Description: {task.description} | Status: {task.status} | Priority: {task.priority} | Tags: {', '.join(task.tags) if task.tags else 'None'}")


def handle_update_command(todo_service, command):
    """
    Handle the 'update' command to update a task.

    Args:
        todo_service (TodoService): The todo service instance
        command (str): The full command string
    """
    parts = command.split(" ", 1)
    if len(parts) < 2:
        print("Usage: update <id>")
        return

    try:
        task_id = int(parts[1])
    except ValueError:
        print("Error: Task ID must be a number")
        return

    task = todo_service.get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} does not exist")
        return

    try:
        new_title = input(f"New Title (current: {task.title}): ").strip()
        new_description = input(f"New Description (current: {task.description}): ").strip()
        new_priority = input(f"New Priority (current: {task.priority}, high/medium/low): ").strip().lower()
        new_tags = input(f"New Tags (current: {', '.join(task.tags) if task.tags else 'None'}, comma-separated): ").strip()

        # If the user just presses enter, keep the current value
        if not new_title:
            new_title = task.title
        if not new_description:
            new_description = task.description
        if not new_priority:
            new_priority = task.priority
        else:
            if not validate_task_priority(new_priority):
                print("Error: Priority must be 'high', 'medium', or 'low'")
                return

        # Process tags
        if not new_tags:
            new_tags = task.tags
        else:
            new_tags = [tag.strip() for tag in new_tags.split(",") if tag.strip()]
            if not validate_task_tags(new_tags):
                print("Error: Tags must be non-empty strings")
                return

        if not validate_task_title(new_title):
            print("Error: Task title cannot be empty")
            return

        updated = todo_service.update_task(task_id, new_title, new_description, new_priority, new_tags)
        if updated:
            print("Task updated successfully")
        else:
            print("Error: Failed to update task")

    except KeyboardInterrupt:
        print("\nUpdate operation cancelled.")
    except EOFError:
        print("\nUpdate operation cancelled.")


def handle_delete_command(todo_service, command):
    """
    Handle the 'delete' command to delete a task.

    Args:
        todo_service (TodoService): The todo service instance
        command (str): The full command string
    """
    parts = command.split(" ", 1)
    if len(parts) < 2:
        print("Usage: delete <id>")
        return

    try:
        task_id = int(parts[1])
    except ValueError:
        print("Error: Task ID must be a number")
        return

    deleted = todo_service.delete_task(task_id)
    if deleted:
        print("Task deleted successfully")
    else:
        print(f"Error: Task with ID {task_id} does not exist")


def handle_mark_command(todo_service, command):
    """
    Handle the 'mark' command to mark a task as complete/incomplete.

    Args:
        todo_service (TodoService): The todo service instance
        command (str): The full command string
    """
    parts = command.split(" ", 2)
    if len(parts) < 3:
        print("Usage: mark <id> <status>")
        return

    try:
        task_id = int(parts[1])
    except ValueError:
        print("Error: Task ID must be a number")
        return

    status = parts[2].lower()
    if status not in ["complete", "incomplete"]:
        print("Error: Status must be 'complete' or 'incomplete'")
        return

    marked = todo_service.mark_task(task_id, status)
    if marked:
        print(f"Task marked as {status}")
    else:
        print(f"Error: Task with ID {task_id} does not exist")


def handle_search_command(todo_service, command):
    """
    Handle the 'search' command to search tasks by keyword.

    Args:
        todo_service (TodoService): The todo service instance
        command (str): The full command string
    """
    parts = command.split(" ", 1)
    if len(parts) < 2:
        print("Usage: search <keyword>")
        return

    keyword = parts[1].strip()
    if not keyword:
        print("Error: Keyword cannot be empty")
        return

    matching_tasks = todo_service.search_tasks(keyword)

    if not matching_tasks:
        print("No matching tasks found.")
        return

    for task in matching_tasks:
        print(f"ID: {task.id} | Title: {task.title} | Description: {task.description} | Status: {task.status} | Priority: {task.priority} | Tags: {', '.join(task.tags) if task.tags else 'None'}")


def handle_filter_command(todo_service, command):
    """
    Handle the 'filter' command to filter tasks by criteria.

    Args:
        todo_service (TodoService): The todo service instance
        command (str): The full command string
    """
    parts = command.split(" ", 2)
    if len(parts) < 3:
        print("Usage: filter <criteria> <value>")
        print("Criteria: status, priority, tag")
        return

    criteria = parts[1].strip()
    value = parts[2].strip()

    if criteria not in ["status", "priority", "tag"]:
        print("Error: Criteria must be 'status', 'priority', or 'tag'")
        return

    if not value:
        print("Error: Value cannot be empty")
        return

    filtered_tasks = todo_service.filter_tasks(criteria, value)

    if not filtered_tasks:
        print(f"No tasks found matching {criteria} = {value}.")
        return

    for task in filtered_tasks:
        print(f"ID: {task.id} | Title: {task.title} | Description: {task.description} | Status: {task.status} | Priority: {task.priority} | Tags: {', '.join(task.tags) if task.tags else 'None'}")


def handle_sort_command(todo_service, command):
    """
    Handle the 'sort' command to sort tasks by method.

    Args:
        todo_service (TodoService): The todo service instance
        command (str): The full command string
    """
    parts = command.split(" ", 1)
    if len(parts) < 2:
        print("Usage: sort <method>")
        print("Method: priority, alphabetical")
        return

    method = parts[1].strip()

    if method not in ["priority", "alphabetical"]:
        print("Error: Method must be 'priority' or 'alphabetical'")
        return

    sorted_tasks = todo_service.sort_tasks(method)

    if not sorted_tasks:
        print("No tasks to sort.")
        return

    for task in sorted_tasks:
        print(f"ID: {task.id} | Title: {task.title} | Description: {task.description} | Status: {task.status} | Priority: {task.priority} | Tags: {', '.join(task.tags) if task.tags else 'None'}")


if __name__ == "__main__":
    main()