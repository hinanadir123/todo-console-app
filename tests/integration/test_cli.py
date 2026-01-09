"""
Integration tests for the CLI.
"""
import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.services.todo_service import TodoService
from src.cli.main import handle_add_command, handle_list_command, handle_update_command, handle_delete_command, handle_mark_command


class TestCLIIntegration(unittest.TestCase):
    """
    Integration tests for the CLI commands.
    """
    
    def setUp(self):
        """
        Set up a fresh TodoService instance for each test.
        """
        self.service = TodoService()
    
    @patch('builtins.input')
    def test_add_command(self, mock_input):
        """
        Test the add command integration.
        """
        mock_input.side_effect = ["Test Task", "Test Description"]
        
        handle_add_command(self.service)
        
        # Verify that a task was added
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Task")
        self.assertEqual(tasks[0].description, "Test Description")
        self.assertEqual(tasks[0].status, "incomplete")
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_list_command_with_tasks(self, mock_stdout):
        """
        Test the list command integration with existing tasks.
        """
        # Add some tasks
        self.service.add_task("Task 1", "Description 1")
        self.service.add_task("Task 2", "Description 2")
        
        handle_list_command(self.service)
        
        output = mock_stdout.getvalue()
        self.assertIn("Task 1", output)
        self.assertIn("Task 2", output)
        self.assertIn("Description 1", output)
        self.assertIn("Description 2", output)
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_list_command_empty(self, mock_stdout):
        """
        Test the list command integration with no tasks.
        """
        handle_list_command(self.service)
        
        output = mock_stdout.getvalue()
        self.assertIn("No tasks found", output)
    
    @patch('builtins.input')
    def test_update_command(self, mock_input):
        """
        Test the update command integration.
        """
        # Add a task first
        task = self.service.add_task("Original Title", "Original Description")
        
        # Mock user input for update
        mock_input.side_effect = ["New Title", "New Description"]
        
        # Simulate command: update 1
        handle_update_command(self.service, f"update {task.id}")
        
        # Verify the task was updated
        updated_task = self.service.get_task_by_id(task.id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")
    
    def test_delete_command(self, ):
        """
        Test the delete command integration.
        """
        # Add a task first
        task = self.service.add_task("Task to Delete", "Description")
        initial_count = len(self.service.get_all_tasks())
        
        # Execute delete command
        handle_delete_command(self.service, f"delete {task.id}")
        
        # Verify the task was deleted
        final_count = len(self.service.get_all_tasks())
        self.assertEqual(final_count, initial_count - 1)
        
        # Verify the task is no longer retrievable
        deleted_task = self.service.get_task_by_id(task.id)
        self.assertIsNone(deleted_task)
    
    def test_mark_command(self):
        """
        Test the mark command integration.
        """
        # Add a task first
        task = self.service.add_task("Test Task", "Description")
        
        # Execute mark command to mark as complete
        handle_mark_command(self.service, f"mark {task.id} complete")
        
        # Verify the task status was updated
        marked_task = self.service.get_task_by_id(task.id)
        self.assertEqual(marked_task.status, "complete")
        
        # Execute mark command to mark as incomplete
        handle_mark_command(self.service, f"mark {task.id} incomplete")
        
        # Verify the task status was updated again
        marked_task = self.service.get_task_by_id(task.id)
        self.assertEqual(marked_task.status, "incomplete")


if __name__ == "__main__":
    unittest.main()