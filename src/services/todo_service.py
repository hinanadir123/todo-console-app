"""
TodoService handles the business logic for todo operations.
"""
from typing import List, Optional, Dict, Any
from src.models.task import Task
from src.lib.utils import validate_task_priority, validate_task_tags


class TodoService:
    """
    Service class that handles business logic for todo operations.

    This class manages the in-memory storage of tasks using a list of Task objects.
    """

    def __init__(self):
        """
        Initialize the TodoService with an empty list of tasks.
        """
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "", priority: str = "medium", tags: List[str] = None) -> Task:
        """
        Add a new task to the list.

        Args:
            title (str): The title of the task
            description (str): Optional description of the task
            priority (str): Priority level of the task ('high', 'medium', 'low')
            tags (List[str]): List of tags associated with the task

        Returns:
            Task: The newly created task with a unique ID and 'incomplete' status
        """
        if tags is None:
            tags = []

        task = Task(task_id=self.next_id, title=title, description=description, status="incomplete",
                   priority=priority, tags=tags)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the list.

        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str = None, description: str = None,
                    priority: str = None, tags: List[str] = None) -> bool:
        """
        Update a task's title, description, priority and/or tags by its ID.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            priority (str, optional): New priority for the task
            tags (List[str], optional): New tags for the task

        Returns:
            bool: True if the task was updated, False if the task was not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            if priority is not None:
                if validate_task_priority(priority):
                    task.priority = priority
                else:
                    return False  # Invalid priority
            if tags is not None:
                if validate_task_tags(tags):
                    task.tags = tags
                else:
                    return False  # Invalid tags
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if the task was not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def mark_task(self, task_id: int, status: str) -> bool:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id (int): The ID of the task to mark
            status (str): The new status ('complete' or 'incomplete')

        Returns:
            bool: True if the task was marked, False if the task was not found or status invalid
        """
        if status not in ["complete", "incomplete"]:
            return False

        task = self.get_task_by_id(task_id)
        if task:
            task.status = status
            return True
        return False

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Find tasks containing the keyword in title or description.

        Args:
            keyword (str): The keyword to search for

        Returns:
            List[Task]: List of tasks containing the keyword
        """
        keyword_lower = keyword.lower()
        matching_tasks = []
        for task in self.tasks:
            if keyword_lower in task.title.lower() or keyword_lower in task.description.lower():
                matching_tasks.append(task)
        return matching_tasks

    def filter_tasks(self, criteria: str, value: str) -> List[Task]:
        """
        Filter tasks based on specified criteria.

        Args:
            criteria (str): The criteria to filter by ('status', 'priority', 'tag')
            value (str): The value to filter by

        Returns:
            List[Task]: List of tasks matching the criteria
        """
        filtered_tasks = []
        for task in self.tasks:
            if criteria == 'status' and task.status == value:
                filtered_tasks.append(task)
            elif criteria == 'priority' and task.priority == value:
                filtered_tasks.append(task)
            elif criteria == 'tag' and value in task.tags:
                filtered_tasks.append(task)
        return filtered_tasks

    def sort_tasks(self, method: str) -> List[Task]:
        """
        Sort tasks based on the specified method.

        Args:
            method (str): The sorting method ('priority', 'alphabetical')

        Returns:
            List[Task]: List of tasks sorted according to the specified method
        """
        if method == 'priority':
            # Define priority order: high > medium > low
            priority_order = {'high': 1, 'medium': 2, 'low': 3}
            return sorted(self.tasks, key=lambda task: priority_order[task.priority])
        elif method == 'alphabetical':
            return sorted(self.tasks, key=lambda task: task.title.lower())
        else:
            # Return unsorted if method is not recognized
            return self.tasks