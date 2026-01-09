"""
Task model representing a single todo item in the application.
"""
from typing import Dict, Any, List


class Task:
    """
    Represents a single todo item in the application.

    Attributes:
        id (int): Unique identifier for the task
        title (str): The title of the task
        description (str): Optional description of the task
        status (str): The completion status of the task ('complete' or 'incomplete')
        priority (str): The priority level of the task ('high', 'medium', or 'low')
        tags (List[str]): List of tags/categories associated with the task
    """

    def __init__(self, task_id: int, title: str, description: str = "", status: str = "incomplete",
                 priority: str = "medium", tags: List[str] = None):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): The title of the task
            description (str): Optional description of the task (default is empty string)
            status (str): The completion status of the task (default is 'incomplete')
            priority (str): The priority level of the task (default is 'medium')
            tags (List[str]): List of tags associated with the task (default is empty list)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.tags = tags if tags is not None else []

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the Task instance to a dictionary.

        Returns:
            Dict[str, Any]: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "tags": self.tags
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """
        Create a Task instance from a dictionary.

        Args:
            data (Dict[str, Any]): Dictionary containing task data

        Returns:
            Task: Task instance created from the dictionary
        """
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            status=data.get("status", "incomplete"),
            priority=data.get("priority", "medium"),
            tags=data.get("tags", [])
        )

    def __repr__(self) -> str:
        """
        String representation of the Task instance.

        Returns:
            str: String representation of the task
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', status='{self.status}', priority='{self.priority}', tags={self.tags})"