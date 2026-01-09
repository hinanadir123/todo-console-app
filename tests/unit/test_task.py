"""
Unit tests for the Task model.
"""
import unittest
from src.models.task import Task


class TestTask(unittest.TestCase):
    """
    Unit tests for the Task class.
    """
    
    def test_task_initialization(self):
        """
        Test that a Task can be initialized with required parameters.
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", status="incomplete")
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.status, "incomplete")
    
    def test_task_default_values(self):
        """
        Test that a Task can be initialized with default values.
        """
        task = Task(task_id=1, title="Test Task")
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "")
        self.assertEqual(task.status, "incomplete")
    
    def test_task_to_dict(self):
        """
        Test that a Task can be converted to a dictionary.
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", status="complete")
        task_dict = task.to_dict()
        
        expected_dict = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "status": "complete"
        }
        
        self.assertEqual(task_dict, expected_dict)
    
    def test_task_from_dict(self):
        """
        Test that a Task can be created from a dictionary.
        """
        task_data = {
            "id": 1,
            "title": "Test Task",
            "description": "Test Description",
            "status": "complete"
        }
        
        task = Task.from_dict(task_data)
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.status, "complete")
    
    def test_task_repr(self):
        """
        Test the string representation of a Task.
        """
        task = Task(task_id=1, title="Test Task", description="Test Description", status="incomplete")
        repr_str = repr(task)
        
        self.assertIn("Task", repr_str)
        self.assertIn("id=1", repr_str)
        self.assertIn("title='Test Task'", repr_str)
        self.assertIn("description='Test Description'", repr_str)
        self.assertIn("status='incomplete'", repr_str)


if __name__ == "__main__":
    unittest.main()